# 07. modul ellenőrzési bizonyítékai

**Ellenőrizve:** 2026-12-03. **Hatókör:** az angol forrás és az új helyi Python
minta kizárólag a `07-LessonsfromEarlyAdoption` alapján. Ez a feljegyzés nem igazolja
a többi modult, a lefordított példányokat, a külső szervereket vagy az éles telepítéseket.

## Eredmény

A helyettesítő Python-szerver és -kliens a hivatalos
`mcp==2.3.0` csomaggal fut. **Kilenc integrációs teszt sikeresen lefutott** a visszaállítása után
a rögzített közvetlen függőségeket egy friss környezetbe. Valós
stdio-alfolyamatokat és nyers, modern kéréseket tesztelnek, nem egy szimulált SDK-t.

A három üzleti forgatókönyv szemléltető jellegű. A korábban állított ügyféleredményeket
és megfelelőségi garanciákat a cikkekben szereplő bizonyítékok nem támasztották alá, ezért
eltávolítottuk őket. A valós ügyféleredmények továbbra is **NEM IGAZOLT**.

## A megállapítások és a helyettesítő megoldások bizonyítékai

Az alábbi eredeti forrásokra mutató hivatkozások a felülvizsgált alapverzióhoz vannak rögzítve,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`nem egy folyamatosan változó ághoz.

| Megállapítás | Eredeti bizonyíték | Megoldás és bizonyíték |
| --- | --- | --- |
| 07-01: Forrás nélkül említett alkalmazók és számszerű eredmények | [Támogatási eredmény](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) állításai szerint 30%-kal csökkentek a költségek, és 45%-kal javult az egységesség; a [pénzügyi eredmény](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) állítása szerint 40%-kal gyorsabbá váltak a telepítések. Ezekhez az értékekhez nem tartozik tanulmány, ügyfélmegjelölés, adatkészlet vagy mérési módszer. | **NEM IGAZOLT**, nem mért eredmények. [README.md](README.md) most egyértelművé teszi, hogy ezek kitalált forgatókönyvek, megőrzi a belőlük levonható szakmai tanulságokat, és meghatározza, hogyan lehetne mérni az eredményeket. Nem állítunk helyettük más teljesítményadatokat. |
| 07-02: A Python-kódrészlet nem futtatható példa a hivatalos SDK-val | [Az eredeti importok és kezelők](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) a következőt használják: `modelcontextprotocol.create_server`, `ServerConfig`, valamint nem definiált alkalmazáskezelőket. A hivatalos SDK tiszta környezetében a `find_spec("modelcontextprotocol")` sikeresen `None`; `mcp.server.mcpserver.MCPServer` importálható volt. | A helyére a következők kerültek: [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) és [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), amelyek a [hivatalos regisztrációs példán](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)alapulnak, valamint valódi stdio-tesztek. |
| 07-03: Az egészségügyi kódrészletnek és a megfelelőségi garanciának nincs futtatható alapja | [Az eredeti C# kódrészlet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) a következőt használja: `MCPHostClient`, `EncryptionLevel.Medical`, valamint `HIPAACompliantAuthProvider` csomag/nélküli projektmegvalósítást, majd teljes HIPAA-megfelelőséget állít. | Helyére egy futtatott, szintetikus egészségügyi hivatkozási eszköz került. A klinikai hasznosság és a megfelelőség továbbra is **NEM IGAZOLT**; nem végeztünk klinikai vagy jogi értékelést. Nem állítjuk, hogy az eltávolított kódrészletet lefordítottuk. |
| 07-04: A pénzügyi kódrészlethez nincs futtatható megvalósítás | [Az eredeti Java-kódrészlet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) hivatkozik a `org.mcp`, `SOCCompliantAccessControl`és alkalmazásspecifikus szolgáltatókra, forráskód vagy build-manifeszt nélkül. | Helyére az MCP-n keresztüli, korlátozott decimális aritmetika került. A tesztek egy ismert eredményt, a nulla/és teljes valószínűségeket, a kitettség helyreállítását, a maximális kitettséget, a félcentes kerekítést és az érvénytelen bemenetet vizsgálják. A régi kódrészlet Java-fordíthatósága **NEM IGAZOLT**; mert ebben a modulban nem volt teljes Java-projekt. |
| 07-05: A rekonstruált Playwright- és Azure-példák nem végrehajtható kiadói megvalósítások | [Az eredeti böngészőkód](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) a következőt használja: `createServer` a `modelcontextprotocol`; [Azure-szakasz](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) menedzselt üzemeltetést mutat be, és egy `mcp.microsoft.com/v1` egyedi erőforrást megvalósítás nélkül. | Helyükre a kiadói forrásokra mutató hivatkozások és konkrét kísérleti korlátok kerültek. A [Playwright-forrás](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) megnevezi a tényleges csomagját. Az [Azure-forrás](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) különbséget tesz a szolgáltatási eszközök és a távoli üzemeltetés között. Egyik külső megvalósítást sem futtattuk. |
| 07-06: A beállítási útmutató nem megfelelő csomagokat és elavult gazdagépre vonatkozó útmutatást tartalmaz | [Az eredeti gyártói útmutató](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) a VS Code konfigurációját ide irányítja: `settings.json`; a 278., 319. és 338. sor régi MarkItDown-, Playwright- és Dev Box-csomagneveket tartalmaz. | [A felülvizsgált útmutató](microsoft-mcp-servers.md) az aktuális gazdagépre vonatkozó útmutatóra és rögzített kiadói bizonyítékokra hivatkozik. A helyes, dokumentált azonosítók: Python, `markitdown-mcp`npm `@playwright/mcp`és a címtárban felsorolt `@microsoft/devbox-mcp`. A telepítés továbbra is **NEM IGAZOLT**; a rögzítetlen, egykattintásos parancsokat eltávolítottuk, nem pedig észrevétlenül más parancsokra cseréltük. |
| 07-07: A régi Foundry-parancs nem az aktuális szolgáltatást ismerteti | [Az eredeti Foundry-beállítás](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) a kísérleti, Git-alapú megvalósítást telepíti. | A [kiadói közlemény](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) kifejezetten elavultnak jelöli ezt az információt, és egy távoli előzetes verzióhoz irányítja az olvasót. Az útmutató most megőrzi ezt a különbségtételt. Az előzetes verzió elérhetősége és a protokoll támogatása továbbra is **NEM IGAZOLT**. |
| 07-08: A külső szerverek leírásai túlzóan állítják a kompatibilitást és az eredményeket | [Az eredeti áttekintés](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) mérés nélkül állít valós hatást; a [böngészős anekdota](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) szerint egy generált teszt már első futtatásra sikeres volt, de nincs hozzá végrehajtható artefaktum. | Minden külső integrációhoz kifejezetten meg van adva a **NEM IGAZOLT** protokoll/végrehajtási korlátja. A forrásleírások nem bizonyítják a felfedezhetőséget, a biztonsági tanúsítást vagy a mért termelékenységet. Az SQL-blog elérhetetlen szerzői attribúcióját és az alá nem támasztott anekdotákat eltávolítottuk. |

Ezek a megállapítások a dokumentációra és a minták reprodukálhatóságára vonatkoznak. Ez a feljegyzés
nem tesz közzé bizalmas sebezhetőségi információkat, és nem állítja, hogy teljes körű
biztonsági értékelést végez.

## Források és verzióellenőrzések

A [legfrissebb specifikáció URL-je](https://modelcontextprotocol.io/specification/latest)
a felülvizsgálat során átirányított `2026-07-28.md` címre. A
[verziózott változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
meghatározza a tesztekben használt állapot nélküli kéréseket, felderítést, eredménymetaadatokat, gyorsítótármezőket és
hibakód-változásokat.

A hivatalos Python SDK címkéje `v2.3.0` a GitHub Git-hivatkozási API-ján keresztül
erre a commitra oldódott fel: `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
A telepített csomag jelentett verziója: `2.3.0`. A regisztrációs, prompt-,
felderítési és adoptálási forrásokra mutató hivatkozások a [minta README-fájljában](samples/python/README.md).
találhatók. A tartományi tesztadatok és a képlet eredeti oktatási kód.

A külső képességek leírásait az alábbi kiadói források alapján ellenőriztük:

| Kiadói adattár | Felülvizsgált változat | Forrás |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Címtár](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) és [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Elavulási közlemény](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

A Dev Box, az SQL és a Microsoft 365 Agents Toolkit leírásai a
Microsoft címtárának tulajdonított információk, nem a megvalósításaik vizsgálatán alapulnak.
Nem állítjuk, hogy a tíz külső integráció bármelyikét futtattuk.

## A helyi ellenőrzések megismétlése

A tárház gyökérkönyvtárából, PowerShellben:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

A rögzített futtatás során a virtuális környezet a munkamenet artefaktumtárolójába került,
nem a tárházba. A parancsok a környezet abszolút Python-futtatható fájlját használták;
a fenti relatív elérési utat használó változat
ennek megfelelő közreműködői munkafolyamat.

| Ellenőrzés | Megfigyelt eredmény |
| --- | --- |
| Futtatókörnyezet | Windows x64, CPython `3.13.17` |
| Függőségek friss visszaállítása | Kilépési kód: 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Kilépési kód: 0; `No broken requirements found.` |
| Python-fordítás | Kilépési kód: 0 |
| Pytest | Kilépési kód: 0; `9 passed` |
| Dokumentált kliens | Kilépési kód: 0; az alábbi mezők voltak megfigyelhetők |
| Markdown-lint | Kilépési kód: 0; CLI `0.24.2`, motor `0.42.2` |

Megfigyelt kliensmezők (részlet, nem a teljes kimenet):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Az [integrációs tesztek](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) igazolják a következőket:

- Tényleges felderítés a szerverről letiltott gyorsítótárazással, majd típusos
  képesség-ellenőrzések, eszközök, erőforrások és promptok.
- Mindkét támogatási téma és az emberi felülvizsgálatot jelölő megjegyzések, a rögzített egészségügyi tesztadat,
  valamint a `"12.00"` várt veszteség eredménye.
- Öt pénzügyi szélsőérték-eset, köztük a nulla/és a teljes veszteség korlátai, a maximális
  kitettség, valamint a fél centes értéknél alkalmazott, fél felfelé kerekítése.
- Kifejezett hibák az ismeretlen/erőforrásokhoz, a hiányzó tesztadat-argumentumokhoz és tizennégy érvénytelen
  pénzügyi értékhez, beleértve a nem véges, negatív, tartományon kívüli,
  túlzott pontosságú, hibás típusú, tudományos jelölésű és záró sortörést tartalmazó bemeneteket.
- Hiányzó erőforrásra adott JSON-RPC `-32602`.
- A teljes, dokumentált kliens külön folyamatként.
- Nyers stdio-felderítés és listázások **inicializálás**, nélkül
  kötelező eredmény- és gyorsítótármezők, szerverazonosító metaadatok, valamint nem támogatott verzió `-32022`.

A nyers kérések függetlenek a magas szintű kliens szerializálásától.
Ez nem kimerítő protokollmegfelelőségi tesztelés.

## Független Inspector CLI-ellenőrzés

2026-12-03-án a hivatalos Inspector CLI ezt a verziót jelezte: `2.17.0` és
sikeresen listázta és meghívta az új szerver eszközeit **modern** módban.
A csak olvasható forráskódtár állapota ellenőrzésre került ennél a verziónál:
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
A Node.js ezt jelezte: `v26.14.0`. Ez bizonyíték erre a **forrásból összeállított CLI-re,**,
nem a közzétett npm-csomagra, a böngészős felületre vagy az Inspector-fára vonatkozó ellenőrzésre.

Mindkét meghívás nullás kilépési kóddal zárult. `tools/list` három eszközt adott vissza:
`lookup_support_article`, `get_training_case`, valamint `estimate_demo_expected_loss`.
A meghívás `estimate_demo_expected_loss` a következőt adta vissza: `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, valamint `formula_version="demo-el-v1"`.

Az alábbi parancsok a fentivel megegyező Python-környezetet használják. Állítsd be a `$node` változót
a Node futtatható fájljára, `$inspector` a forrásból készült build
`clients\cli\build\index.js`értékére, valamint `$artifacts` egy létező, privát ideiglenes
könyvtárra, amely tartalmazza a `inspector-client.json` fájlt, a következő `{}`értékkel. A konfiguráció és az állapot
ebben az ideiglenes könyvtárban marad, nem egy másik felhasználó Inspector-konfigurációjában.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` a decimális bemeneteket karakterláncként őrzi meg, ahelyett, hogy
kulcs/érték-konverzióra támaszkodna. Minden parancs saját stdio-szerverfolyamatot indít.
A rögzített futtatás a teljes eredmény-JSON-fájlokat és a hozzájuk tartozó
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`valamint
`module07-inspector-loss.stderr.log` fájlokat is elmentette a munkamenet artefaktumtárolójába. A feldolgozott
eredményeknél ellenőriztük, hogy pontosan három eszközt tartalmaznak-e, és sikeres, szintetikus
várt veszteség eredményt adnak-e: `"12.00"`.

Ez kizárólag a helyi szerverre vonatkozó, több kliensből származó bizonyítékot egészít ki. Nem ellenőrzi
a külső integrációkat, a HTTP-t, a felületi munkafolyamatokat vagy a teljes protokollmegfelelőséget.

## Korlátok és folyamatos ellenőrzés

**NEM IGAZOLT:** a HTTP-átvitel és a fejlécek, a távoli OAuth-/hitelesítés, a felhőbeli
telepítés, a böngészős munkafolyamatok, az EHR-/adatbázis-integrációk, a szolgáltatói hívások,
a klinikai hatásosság, a kockázati modell érvényessége, a megfelelőség, a külső szerverek
módosításai, a nem Windows-alapú futtatás, valamint a CPythonétól eltérő futtatókörnyezeti verziók.
`3.13.17`Ezek közül egyiket sem követelték meg és egyiket sem tesztelték a helyi tesztadatokon végzett ellenőrzések.

A függőségek közvetlen verziói rögzítettek, de a tranzitív függőségek teljes zárolási fájlja nem készült el.
A csomagok jövőbeli elérhetőségéhez és a jövőbeli tiszta visszaállításokhoz új bizonyítékokra lesz szükség.
Ezeknek az ellenőrzéseknek a sikeres teljesítése nem igazolja a jövőbeli naprakészséget vagy biztonságot.

Az ellenőrzési szerződés része `requirements-test.txt`a pytest
fenti parancsa és a dokumentált kliensparancs. Ezt átadtuk az összehangolt gyökérszintű CI-ért felelős
tulajdonosnak; ez a csak erre a modulra kiterjedő módosítás nem szerkeszti a gyökérszintű munkafolyamatokat,
és nem állítja, hogy ezek a munkafolyamatok lefutottak.

Az angol nyelvű módosítások, amelyek szokásos automatikus újrafordítást igényelnek:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, valamint
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
A `translations/` alatti fájlokat, illetve a `translated_images/` alatti fájlokat nem módosítottuk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->