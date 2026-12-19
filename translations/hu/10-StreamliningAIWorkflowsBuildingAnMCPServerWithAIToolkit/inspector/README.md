# A gyakorlati feladatok kiszolgálóinak vizsgálata

Ez a lecke a következő specifikációra épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Az MCP Inspector egy opcionális kliens a kiszolgálók
képességeinek listázására és meghívására. Használja a [2–4. laborban](../README.md#learning-path) a
modul Python-környezetének telepítése után. Szüksége lesz az Inspector **2.18.0**,
2.18.0-s verziójára, a Node.js **26.14.0 LTS verziójára**, a Gitre, valamint hozzáférésre a forráskódtárhoz és az npm-hez.
Az Inspectort tartsa elkülönítve a Python-kiszolgálók futásidejű függőségeitől.
Ez az eljárás a hivatalos forrás következő, változatlan revízióját használja:
`20660ba5501e9a2637f46301782fdb4c595cad7e`, amelynek címkéje `2.18.0`.

A forrásból való buildeléssel elkerülhető a megfelelő Inspector-csomag
csomagnyilvántartásbeli elérhetőségétől való függés. Ha egy függőség ellenőrzése vagy telepítése sikertelen,
a folytatás előtt oldja meg a problémát, ahelyett hogy egy régebbi Inspectort használna.

## A hivatalos CLI buildelése

A parancsokat a Module 10 könyvtárból futtassa PowerShellben. Ha a Windowsban használt munkapéldány
elérési útja megközelíti a maximális hosszúságot, használjon rövidebb elérési utat:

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

A várt eredmény: `2.18.0`. A forrás revíziója változatlan marad. Az explicit helyi
függőség-felülírások megtartják a gyakorlati feladatokhoz rögzített, változatlan hivatalos cross-spawn
7.1.1 forrásverziót és a rögzített shell-quote verziót, valamint frissítik a minimatch-et. A szűk hatókörű
lockfile-frissítés rögzíti az ezekhez tartozó artefaktumok integritási adatait a következő előtt: `npm ci`; őrizze meg
az így létrejövő helyi lockfile-t. A telepítések letiltják az életciklusszkripteket; a build
egy explicit, felülvizsgált lépés. Ne futtassa a következőt: `npm audit fix` és ne lazítsa az integritás-ellenőrzéseket
a telepítés sikeressé tétele érdekében. A sikertelen vagy nem elérhető audit felülvizsgálatot igényel, nem
állítható róla, hogy nem talált problémát. Használjon jóváhagyott npm-csomagnyilvántartást, ha a hivatalos
nem érhető el.

## Mindhárom labor kipróbálása stdio-n keresztül

Állítsa be a következőt: `$python` az alábbi környezetre: [modulvalidációs környezet](../README.md#install-and-test-the-complete-module).
A parancsot a Module 10 könyvtárból futtassa, ne ebből a `inspector` dokumentációs könyvtárból:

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

A modern korszak a következőt használja: `server/discover`, nem pedig ezt: `initialize`. A böngészőeredmény
várhatóan tartalmazza a következőt: `MCP browser lesson`, az időjárási eredmény pedig
szintetikus seattle-i időjárásként azonosítja az adatokat. Az Inspector normalizálja a CLI-eredményeket, és elhagyhatja a protokollüzenet burkolatának következő mezőjét:
`resultType: "complete"`; a valódi SDK-val végzett tesztek ellenőrzik ezt a nyers mezőt. A
Git/szerkesztő példa
szándékosan úgy listázza az eszközöket, hogy nem engedélyez mellékhatásokat. Az
[izolált tesztjei](../lab4/code/github_mcp_server/README.md#debug-and-test)
ténylegesen klónoznak egy ideiglenes tesztállományt, és rögzítik a szerkesztő indítását.

## A Streamable HTTP kipróbálása

Egyszerre egy kiszolgálót indítson el a dokumentációjában szereplő `http` paranccsal. Egy másik
terminálban térjen vissza a Module 10 könyvtárba, és állítsa be újra a következőket: `$inspector` és `$modern` majd
futtassa:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Ismételje meg a böngésző-, az időjárási és a Git/szerkesztő kiszolgáló esetén. Állítsa le az egyes figyelőfolyamatokat
a portjuk újbóli használata előtt. Vizsgálja meg az útválasztási fejléceket és a metaadatokat a
[valódi SDK-val végzett HTTP-tesztekben](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); a HTTP 200-as válasz önmagában
nem bizonyítja a protokollnak való megfelelést.

## Opcionális webes felület és vizuális hibakeresés

A fenti, csak CLI-t tartalmazó build nem tartalmazza a webes felületet vagy az indítót. Ha ezeket
ugyanabból az ellenőrzött forrásból szeretné buildelni, telepítse az alprojektjeiket, és futtassa az eredeti projekt
buildszkriptjeit:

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

Nyissa meg az Inspector által kiírt teljes helyi URL-t, az esetleges tokennel együtt. Tartsa
titokban a tokent és a proxyt, csatlakozzon a loopback
végponthoz, listázza a képességeket, és hívja meg a teszteszközt. Ne tiltsa le
az Inspector hitelesítését, és ne tegye nyilvánosan elérhetővé a proxyt.

A webes felülírások függetlenek a gyökérkönyvtár felülírásaitól, mert az npm
külön projektként kezeli azt a könyvtárat. Ha az opcionális felület nem érhető el,
használja a fenti CLI-parancsokat. A munka végeztével állítsa le az indítót és a kiszolgálót.

## Hibaelhárítás

- Ha a forrás revíziója eltér, álljon meg, és ellenőrizze a címkét és a hálózati forrást.
- Ha egy telepítés vagy audit sikertelen, vizsgálja meg a jelzett függőségi vagy csomagnyilvántartási
  hibát; ne kerülje meg az ellenőrzéseket.
- Ha a kliens nem tud HTTP-n keresztül csatlakozni, ellenőrizze, hogy a kiszolgáló fut-e a
  megadott URL-en, és hogy másik folyamat nem foglalja-e a portot.

Térjen vissza a következők egyikéhez: [2. labor](../lab2/README.md), [3. labor](../lab3/README.md)vagy
[4. labor](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->