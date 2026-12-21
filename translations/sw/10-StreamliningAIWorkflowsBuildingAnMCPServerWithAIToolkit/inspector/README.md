# Kagua seva za warsha

Somo hili linalenga [Vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector ni mteja wa hiari wa kuorodhesha na kuita
uwezo wa seva. Itumie pamoja na [Maabara 2–4](../README.md#learning-path) baada ya
kusakinisha mazingira ya Python ya moduli. Unahitaji Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git, na ufikiaji wa hifadhi ya msimbo na npm.
Weka Inspector kando na vitegemezi vya wakati wa utekelezaji vya seva za Python.
Utaratibu huu hutumia chanzo rasmi katika marekebisho yasiyobadilika
`20660ba5501e9a2637f46301782fdb4c595cad7e`, yenye lebo `2.18.0`.

Ujenzi huu kutoka chanzo huepusha kutegemea upatikanaji kwenye rejista wa kifurushi kinacholingana cha Inspector. Ikiwa
ukaguzi wa vitegemezi au usakinishaji utashindwa, tatua tatizo hilo
kabla ya kuendelea badala ya kutumia Inspector ya zamani.

## Jenga CLI rasmi

Tekeleza ukiwa kwenye saraka ya Module 10 katika PowerShell. Ikiwa checkout yako ya Windows
inakaribia kikomo cha juu cha urefu wa njia, tumia njia fupi ya checkout badala yake:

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

Tarajia `2.18.0`. Marekebisho ya chanzo yanasalia bila kubadilika. Ubatilishaji wa utegemezi wa wazi wa hapa
unahifadhi pin ya chanzo rasmi na isiyobadilika ya cross-spawn ya 7.1.1 ya warsha
na pin ya shell-quote, na kusasisha minimatch. Sasisho la lock lenye upeo finyu
hurekodi uadilifu wa kifaa chake kabla ya `npm ci`; hifadhi
lockfile ya hapa inayotokana. Usakinishaji huzima hati za lifecycle; ujenzi ni
hatua ya wazi iliyokaguliwa. Usikimbize `npm audit fix` au kulegeza ukaguzi wa uadilifu
ili kufanya usanidi ufaulu. Ukaguzi wa usalama ukishindwa au kutopatikana, unahitaji mapitio; usidai kuwa matokeo ni safi.
Tumia rejista ya npm iliyoidhinishwa ikiwa rejista rasmi haipatikani
.

## Jaribu maabara zote tatu kupitia stdio

Weka `$python` kwa [mazingira ya uthibitishaji ya moduli](../README.md#install-and-test-the-complete-module).
Tekeleza ukiwa kwenye Module 10, si kwenye saraka hii ya `inspector` nyaraka:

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

Enzi ya kisasa hutumia `server/discover`, si `initialize`. Tarajia matokeo ya kivinjari
kujumuisha `MCP browser lesson`, na matokeo ya hali ya hewa kutaja
hali ya hewa ya kubuni ya Seattle. Inspector husawazisha matokeo ya CLI na inaweza kuacha bahasha ya waya ya
`resultType: "complete"`; majaribio ya real-SDK huthibitisha sehemu hiyo ghafi. Mfano wa
Git/kihariri
huorodhesha zana kimakusudi bila kuruhusu athari za kando. Majaribio yake
[yaliyotenganishwa](../lab4/code/github_mcp_server/README.md#debug-and-test)
hujaribu uundaji halisi wa nakala ya faili ya muda na kunasa uzinduzi wa kihariri.

## Jaribu Streamable HTTP

Anzisha seva moja kwa wakati mmoja kwa kutumia `http` amri yake iliyoandikwa. Katika
kituo kingine, rudi kwenye Module 10 na uweke `$inspector` na `$modern` tena, kisha
tekeleza:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Rudia kwa seva za kivinjari, hali ya hewa, na kihariri cha Git/seva. Simamisha kila kisikilizaji
kabla ya kutumia tena mlango wake. Kagua vichwa vya uelekezaji na metadata katika
[majaribio ya HTTP ya real-SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); jibu la HTTP 200 pekee
halithibitishi ufuataji wa itifaki.

## Kiolesura cha wavuti cha hiari na utatuzi wa hitilafu kwa kuona

Ujenzi wa CLI pekee ulio hapo juu haujumuishi kiolesura cha wavuti au kizindua. Ili kujenga vipengele hivyo
kutoka kwenye chanzo kilekile kilichothibitishwa, sakinisha miradi yake midogo na utekeleze hati za ujenzi za
mradi wa upstream:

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

Fungua URL kamili ya hapa iliyochapishwa na Inspector, ikijumuisha tokeni yoyote. Weka
tokeni na proksi kuwa vya faragha, unganisha kwenye endpoint ya loopback,
orodhesha uwezo, na uendeshe zana ya fixture. Usizime
uthibitishaji wa Inspector au kufichua proksi hadharani.

Ubatilishaji wa wavuti hauhusiani na ubatilishaji wa mzizi kwa sababu npm huchukulia
saraka hiyo kama mradi tofauti. Ikiwa kiolesura cha hiari hakipatikani,
tumia amri za CLI zilizo hapo juu. Simamisha kizindua na seva ukimaliza.

## Utatuzi wa matatizo

- Ikiwa marekebisho ya chanzo ni tofauti, simama na ukague tagi na chanzo cha mtandao.
- Ikiwa usakinishaji au ukaguzi wa usalama utashindwa, kagua utegemezi au kosa la rejista
  lililoripotiwa; usipite ukaguzi.
- Ikiwa mteja hawezi kuunganisha kupitia HTTP, hakikisha seva inaendeshwa kwenye
  URL iliyoonyeshwa na kwamba hakuna mchakato mwingine unaotumia mlango huo.

Rudi kwenye [Maabara ya 2](../lab2/README.md), [Maabara ya 3](../lab3/README.md), au
[Maabara ya 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->