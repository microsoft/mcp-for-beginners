# Dokumentációkeresés és tanulási tervek az MCP-vel

A hivatalos MCP Python SDK segítségével keress dokumentációt, és állíts össze egy
hetekre lebontott tanulási tervet. Mindkét parancssori forgatókönyv alapértelmezés szerint egy valódi helyi
MCP-kiszolgálóval működik, hitelesítő adatok és a telepítés utáni hálózati hozzáférés nélkül.
Ugyanezek a kliensek távoli Streamable HTTP-végpontokat is támogatnak.

Ez a lecke az [MCP 2026-07-28-i specifikációját célozza](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a megoldás támogatja a [dokumentációs esetet](../../README.md), egy
középhaladó gyakorlat, amelynek becsült időtartama 45–90 perc, a beállítást nem számítva. Végezze el
a [kliens bemutatását](../../../../03-GettingStarted/02-client/README.md)
először. Az ügyfél keresést kér; a helyi szerver egy kis,
válogatott hivatkozáskészletet biztosít. Az alábbi útmutató a helyi szerverhez csatlakozik
Streamable HTTP-n keresztül, a következő használatával `--server`. `--server` (vagy a(z)
`--server demo`), az ügyfél elindítja a helyi szervert, és a következőn keresztül kommunikál
szabványos bemeneten és kimeneten (stdio) ehelyett.

## Előfeltételek és telepítés

Használjon Python 3.10-es vagy újabb verziót. Ezt a mintát Python 3.13.17-tel teszteltük, és
`mcp==2.3.0`. Ebből a könyvtárból:

```shell
python -m venv .venv
```

Aktiválja a környezetet:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Nincs szükség Azure OpenAI-modellre, Azure-hitelesítő adatokra vagy fizetős üzembe helyezésre.

## Az offline szerver indítása

Ebből a könyvtárból indítsd el a demót a loopback címen, egy aktivált terminálban:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Hagyd futni a gyakorlatok alatt, és futtasd az alábbi kliensparancsokat egy
második, aktivált terminálban, ugyanabban a könyvtárban. Ha végeztél, állítsd le a szervert a Ctrl+C billentyűkombinációval
A loopback csak a saját gépedről fogad kapcsolatokat; ez a bemutató
nem használ hitelesítést, és nem éles környezetbe szánt telepítés.

## 1. forgatókönyv: Dokumentáció keresése

Indíts interaktív keresést:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Adja meg `Azure Functions`, `Key Vault`, vagy `MCP`; adja meg `exit` vagy `quit` a leállításhoz.
Egyetlen reprodukálható lekérdezéshez:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

A `demo_server.py` kiszolgáló a `microsoft_docs_search` eszközt
`MCPServer`segítségével teszi elérhetővé. Egy kis, gondosan összeállított hivatkozáskészletben keres, és megjelöli
minden választ `OFFLINE DEMO`címkéz; nem állítja, hogy élő Learn-tartalmat kérdez le.
Ha egy témához nincs találat, a rendszer kifejezetten a „Nincs egyező helyi hivatkozás” üzenetet jeleníti meg.
Az egyszeri lekérdezés parancsánál erre számítson `MCP 2026-07-28: server discovery verified.`
és egy `OFFLINE DEMO` eredményt, amely az Azure Functions áttekintő URL-jét tartalmazza.

## 2. forgatókönyv: Tanulási terv készítése

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Hagyd el az argumentumokat a téma és az időtartam interaktív megadásához. Az időtartam
1–12 hétre korlátozódik a távoli kérések számának korlátozása érdekében. Az ügyfél a következőket keresi:
alapokat az első héten, oktatóanyagokat a köztes hetekben, valamint egy projekt/áttekintését a
utolsó héten. Az egyhetes terv az alapokkal kezdődik.

A kimenet hetente egy szakaszt tartalmaz, valamint az eszköz dokumentációs tartalmát,
beleértve a forrás-URL-eket is. Ez egy determinisztikus, keresésalapú terv, **nem**
LLM által generált válasz vagy ellenőrzött tanúsítási tematika. Az eredmények átfedhetnek
a hetek között; az offline demóban szándékosan csak néhány hivatkozás van. Tekintsd át
a forrásokat, és igazítsd a gyakorlatokat a tanulási céljaidhoz.
A fenti parancsnál ellenőrizd a `# Study plan: Azure Functions` és a szakaszokat
`## Week 1` és `## Week 4`között. A nulla hetes értéket még a csatlakozás előtt elutasítja.

## Hibaelhárítás

- **`No module named mcp`:** Aktiválja a virtuális környezetet, majd futtassa újra a
  fenti telepítési parancsokat ugyanazzal a `python` végrehajtható fájllal.
- **Az aktiválás le van tiltva a PowerShellben:** Futtassa közvetlenül a virtuális környezet
  értelmezőjét a `-m pip` telepítéshez, valamint a fenti kiszolgáló
  és kliensparancsokban a(z) `python` értékére cserélve `.\.venv\Scripts\python.exe`.
- **Nincs egyező helyi hivatkozás:** Próbálja meg `Azure Functions`, `Key Vault`, vagy `MCP`.
  Az offline demó nem keres tetszőleges témákra.
- **A távoli felderítés nem sikerül:** Ellenőrizze az URL-t és a szolgáltató által támogatott revíziót.
  Csak `--legacy-server` értéket szándékosan egy régebbi végponthoz használja; ez nem
  bizonyítja az aktuális protokoll támogatását.
- **Hiányzik a keresőeszköz:** Győződjön meg róla, hogy a kiválasztott kiszolgáló biztosítja a(z)
  `microsoft_docs_search`; nem minden MCP-kiszolgáló biztosítja ezt az eszközt.
- **A helyi stdio-felderítés időtúllépés miatt meghiúsul:** Windows alatt, Python 3.13.14-gyel és
  `mcp==2.3.0`, az alapértelmezett demó időtúllépésbe futott a(z) `server/discover` művelet során, egy
  környezetben. A(z) `$env:PYTHONUNBUFFERED = "1"` PowerShellben történő beállítása lehetővé tette, hogy
  néhány stdio-hívás sikeres legyen ebben a környezetben, de nem szüntette meg az összes
  időtúllépést. Próbálja ki a [loopback HTTP-kiszolgálót](#start-the-offline-server) helyette
  ha egy hívás továbbra is meghiúsul. Az eredmények más konfigurációk esetén eltérhetnek.

## Modern távoli szerverek

Válassza ki saját modern végpontját ezzel `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Az [offline szerver](#start-the-offline-server) fent egy példa. Tartsd
loopback interfészhez kötve; nincs hitelesítése.

A kliens **MCP 2026-07-28** kifejezetten használja. Továbbítja `server/discover`,
ellenőrzi a szerver által megadott `supportedVersions`, elfogadja ezt az eredményt, felsorolja az eszközöket, majd
meghívja `microsoft_docs_search`. Az SDK dátummódja önmagában is elindíthatja a felderítést
helyben, ezért a kifejezett `send_discover` fontos a szerver ellenőrzésekor.
Nincs modern `initialize` kézfogás. Az SDK kérésenkénti metaadatokat biztosít
és HTTP-útválasztási fejléceket, többek között `Mcp-Method` és `Mcp-Name` az eszközhívásokhoz.

Az elutasított felderítés nem nulla kilépési kóddal hibára fut. Az ügyfél soha nem
vált vissza automatikusan alacsonyabb szintre. A szöveges tartalomról nem feltételezi, hogy JSON; a kizárólag strukturált
eredményeket szerializálja, az eszközhibák, az üres eredmények és a nem támogatott, nem szöveges
tartalmak pedig kifejezetten hibát okoznak, ahelyett hogy sikeres tanulási tervvé válnának.

## Microsoft Learn: Kifejezett örökölt interoperabilitás

Ekkor, **2026. december 3-án**, egy valódi SDK-kérés erre:
`https://learn.microsoft.com/api/mcp` a következőt adta vissza:
`Method 'server/discover' is not available.` Élő keresés és egy kéthetes terv
csak kifejezett, régi protokollokkal való együttműködés esetén járt sikerrel, a következő verziót egyeztetve **2025-06-18**.
Ez nem bizonyíték arra, hogy a külső szolgáltatás támogatja az MCP 2026-07-28-at.

A [december 5-i vezetékes megfigyelések](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
megőrzik a modern felderítési hibát és egy különálló örökölt kézfogás/katalógus
lista. Ismét megfigyelték 2025-06-18-at anélkül, hogy bármilyen eszközt használtak volna. Ezek a dátummal ellátott
rögzítések kiegészítik, nem pedig felváltják a december 3-i megfigyelést.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Ezek csak olvasási célú hálózati hívások. `--legacy-server` kiírja a ténylegesen egyeztetett
verziót a standard hibakimenetre, és kifejezetten kiválasztott végpontot igényel. Csak akkor használd, ha
egy régebbi külső kiszolgálót kívánsz tesztelni, nem pedig a modern támogatást igazolni.
Amikor a szolgáltató frissít, távolítsd el a kapcsolót, és futtasd újra a szigorú felderítési ellenőrzést.
Ezekhez a Learn-lekérdezésekhez nincs szükség API-kulcsra vagy Azure-fiókra.

## Megismételhető offline ellenőrzés

A tároló gyökeréből, miután telepítetted ennek a mintának a függőségeit:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

A tesztek valódi `MCPServer` példányokat indítanak el, a telepített `Client`, és
csak a dokumentációszolgáltató kimenetét injektálják. A HTTP-tesztek azokat a kéréseket vizsgálják, amelyeket ténylegesen
a loopbacken keresztül küldenek: felderítés, eszközök listázása/meghívása, verziómetaadatok,
`Mcp-Method`, `Mcp-Name`valamint az inicializálási kézfogás vagy munkamenet hiánya
fejlécet. Emellett tesztelik a CLI-alfolyamatokat, az alapértelmezett stdio módot, a heti
tartalmat, a bemeneti korlátokat és a hibák továbbadását. Nem lépnek kapcsolatba felhőszolgáltatásokkal.

Az offline tesztek nem bizonyítják, hogy a VS Code, a hitelesített szolgáltatók vagy
a harmadik féltől származó felhőtelepítések támogatják a célverziót.

## 3. forgatókönyv: Dokumentáció a szerkesztőben

A natív Copilot beállításához lásd a `mcpServers` példát a
[szerkesztőn belüli útmutatót](../scenario3/README.md). A mellékelt
[konfigurációs fájl](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) a szerkesztő által kezelt `servers`
formátumot kizárólag a meglévő Local harness-kompatibilitás érdekében használja; ne használja natív
munkaterület-gyökérként `.mcp.json`. A VS Code kezeli a saját protokollkompatibilitását, ezért
önmagában a konfiguráció nem igazolja a célverzió támogatását.

## Források

- [Hivatalos Python SDK a v2.3.0 verzióban](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Kliensimplementáció](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Munkamenet-felderítési implementáció](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 verziókezelése](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP-kiszolgáló](https://github.com/MicrosoftDocs/mcp)

## Mi következik

Térjen vissza az [esettanulmányhoz](../../README.md#check-your-understanding) hogy összehasonlítsa
a helyi és távoli kereséseket, vagy próbálja ki az opcionális [VS Code-ágat](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->