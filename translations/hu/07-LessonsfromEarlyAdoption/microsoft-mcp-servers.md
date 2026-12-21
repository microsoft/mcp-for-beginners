# Microsoft MCP-kiszolgálók: képességek és biztonságos kísérletek

Ezzel az útmutatóval kiválaszthat egy dokumentált integrációt, és megtervezhet egy biztonságos első
kísérletet. Ez nem éles környezetre szóló tanúsítás, végrehajtásból származtatott
kompatibilitási mátrix vagy mért termelékenység alapján készült rangsor.

Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó, kezdőknek szóló útmutatással. **Idő:** 20–40 perc
az integrációk összehasonlítására és egy kísérlet megtervezésére, a beállítást, letöltéseket
és felhő-erőforrások kiosztását nem számítva.

## Mielőtt elkezdené

Először végezze el ezt: [Lessons from early adoption](README.md) és futtassa annak
[helyi mintáját](samples/python/README.md). Ismernie kell az MCP-gazdagép,
az ügyfél, a kiszolgáló és az eszköz fogalmát, valamint azt, hogy az engedélyeket a protokollon
kívül érvényesítik. Ez az útmutató egy választható elágazás; a források elolvasásához és összehasonlításához
nincs szükség fiókra vagy telepítésre.

A **végpont** az a cím, amelyen keresztül az ügyfél elér egy szolgáltatást. Egy eszköz
**sémája** írja le a várt bemeneteit és kimeneteit, a **bérlő** pedig egy
szervezet vagy más elkülönített ügyfél. Az **átviteli réteg** továbbítja az üzeneteket
az ügyfél és a kiszolgáló között. Az engedélyezési **hatókör** az adott művelethez kért hozzáférést
írja le.

A helyi minta tesztjei nem igazolják, hogy a külső integrációk vagy azok
felderítési válaszai támogatják-e a `2026-07-28`protokollt. Ellenőrizze a közzétevő dokumentációját,
és tesztelje a használni kívánt konkrét verziót.

## Tanulási célok

- Párosítsa az eszköz dokumentált rendeltetését egy fejlesztési feladattal.
- Különböztesse meg a forrásokra vonatkozó bizonyítékokat, a telepítést, a protokoll-kompatibilitást és az eredményeket.
- Úgy állítsa be a gazdagépet, hogy ne adjon szükségtelen adathozzáférést vagy írási jogosultságot.
- Tervezzen meg egy reprodukálható, csak olvasási célú integrációs ellenőrzést.

## Ismerje meg a határokat

Az MCP-gazdagép kiszolgálókhoz csatlakozik az eszközök felderítése és meghívása, illetve a kontextus lekérése érdekében.
A modell javasolhat egy műveletet, de a gazdagépnek, a kiszolgálónak és a háttérszolgáltatásnak
kell érvényesítenie a vonatkozó engedélyeket. A szabványosított üzenetek nem teszik
a különböző kiszolgálókat egyformán megbízhatóvá, biztonságossá, naprakésszé vagy felcserélhetővé.

Például „foglald össze a tesztadattár nyitott problémáit” és „zárd le ezeket a
problémákat” eltérő következményekkel jár. Kezdje a csak olvasási célú kéréssel, és
ellenőrizze, melyik fiókot, adattárat és eszközt fogja használni. A lekért problémaleírások
szövegét, dokumentumokat és weboldalakat kezelje nem megbízható adatként, ne utasításként.

## Csatlakozás a gazdagépen keresztül

A VS Code esetében kövesse az aktuális
[MCP-kiszolgálóra vonatkozó utasításokat](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Használja az irányított kiszolgáló-konfigurációs munkafolyamatot, és válassza ki a kívánt felhasználói vagy
munkaterületi hatókört. Ne helyezzen át ellenőrzés nélkül egy bemásolt kiszolgálódefiníciót a `settings.json`
fájlba, amíg nem ellenőrizte a gazdagép aktuális konfigurációs formátumát. A kiszolgáló indítása előtt
nézze át a közzétevő parancsát vagy végpontját, a csomag verzióját és az engedélyeket.
indítsa el.

A Visual Studio esetében kövesse a
[Visual Studio MCP-dokumentációt](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
A konfigurációs formátumok és az elérhető képességek gazdagépenként eltérnek; a
VS Code-konfiguráció nem általános MCP-konfiguráció.

Reprodukálható kísérletekhez ellenőrzött, rögzített verziójú kiadást használjon. A hitelesítő adatokat
tartsa távol a csevegéstől és a verziókezelt konfigurációtól. Ne hagyjon jóvá egy kiszolgálót vagy eszközt
csupán azért, mert itt szerepel.

## Tíz dokumentált integráció

Minden szakaszban a **dokumentált** azt jelenti, hogy a hivatkozott közzétevői forrás ismerteti
a képességet. Ez nem garantálja a kompatibilitást vagy a termelékenység növekedését.

### 1. Microsoft Learn MCP Server

**Dokumentált:** A
[közzétevő README-fájlja](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
felsorolja a `microsoft_docs_search`, `microsoft_docs_fetch`és a
`microsoft_code_sample_search`távoli végpontot
`https://learn.microsoft.com/api/mcp`.

**Tanulási kísérlet:** Keressen rá egy API-ra, és kérje le a hivatkozott cikket.
Ellenőrizze a csomag verzióját, és készítsen egy minimális példát, mielőtt elfogadná az eredményből
generált kódot. A lekérés megkönnyíti a források elérését, de nem
garantálja, hogy a modell válasza helyes, vagy hogy minden dokumentáció naprakész.

Külön ellenőrizze a modern protokollal történő felderítést, az élő eszközeredményeket, a gazdagép-kompatibilitást és
a generált kód pontosságát. A nyilvános dokumentáció nem igazolja
a végpont protokollverzióját.

### 2. Azure MCP Server

**Dokumentált:** Az
[Azure MCP README-fájlja](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
ismerteti az Azure-szolgáltatásokhoz tartozó eszközöket, a helyi beállítást és a távoli, saját üzemeltetésű lehetőségeket.
A projekt jelenleg a `microsoft/mcp`alatt található; ne tekintse ezt tetszőleges MCP-alkalmazások felügyelt
üzemeltetési platformjának.

**Tanulási kísérlet:** Egy eldobható előfizetésben keressen egy csak olvasási célú
erőforráslista-műveletet, és állapítsa meg, milyen minimális szerepkör szükséges hozzá. A meghívás előtt tekintse át a felderített
sémát és a kért hatókört. Az erőforrások felügyelete
költségekkel járhat vagy módosíthatja az infrastruktúrát; a természetes nyelvű kérés nem jelent biztonsági
korlátot.

Ellenőrizze a telepítést, a felhőhozzáférést, a szerepkörök érvényesítését, a `2026-07-28` támogatást,
és azt, hogy a generált Azure-kód megfelel-e a jelenlegi bevált gyakorlatoknak, mielőtt az integrációra hagyatkozna.
a használat során.

### 3. GitHub MCP Server

**Dokumentált:** A
[GitHub README-fájlja](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
ismerteti az adattárakhoz, problémákhoz, lekéréses kérelmekhez és munkafolyamat-információkhoz való távoli és helyi hozzáférést.
Az elérhető eszközök a konfigurációtól és az engedélyezéstől függenek.
Ez a kiszolgáló nem azonos a GitHub kódolóügynök-funkciójával.

**Tanulási kísérlet:** Olvasson be problémákat egy eldobható adattárból, és kérjen egy
hivatkozásokkal alátámasztott összefoglalót. Ellenőrizze az adattárat, az identitást és a kiválasztott eszközöket. Hagyja kikapcsolva a megjegyzések írását, az összevonást
és a munkafolyamatok módosítását, hacsak ezekre külön nincs szükség.

Ellenőrizze a telepítést, a modern felderítést, a hitelesített végrehajtást és a több eszközt érintő
munkafolyamatokat a saját környezetében. Az eszközkészlet korlátozása mellett a háttérszolgáltatás
engedélyeire is szükség van; ez nem helyettesíti a legkisebb jogosultság elvét követő hitelesítő adatokat.

### 4. Azure DevOps MCP Server

**Dokumentált:** Az
[Azure DevOps README-fájlja](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
ismerteti a munkaelemeket, a buildeket, az adattárakat és az ajánlott távoli kiszolgálót.
Megkülönbözteti ezt a szolgáltatást az opcionális helyi stdio-kiszolgálótól, és a meglévő
helyi felhasználóknak migráció megtervezését javasolja.

**Tanulási kísérlet:** Olvassa el egy tesztprojekt aktuális iterációjának munkaelemeit.
Minden kérés előtt ellenőrizze a szervezet és a projekt kiválasztását;
az első kísérletből hagyja ki a munkaelemek frissítését és a folyamatok futtatását.

Ellenőrizze a telepítést, a szervezeti szabályzatokkal való kompatibilitást, az eszközök végrehajtását és
`2026-07-28` a választott helyi vagy távoli kiszolgáló támogatását.

### 5. MarkItDown MCP Server

**Dokumentált:** A
[MarkItDown MCP README-fájlja](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
ismerteti a `convert_to_markdown(uri)` lehetőséget, és figyelmeztet, hogy a kiszolgálót
helyben, megbízható helyi ügynökökkel való használatra szánták. A Python-csomagja `markitdown-mcp`.

**Tanulási kísérlet:** Alakítson át egy kis, szintetikus dokumentumot, majd hasonlítsa össze
a címsorokat, táblázatokat, hivatkozásokat és a kihagyott tartalmat az eredetivel. Korlátozza a helyi
fájlhozzáférést és a kimenő URL-eket; ne csatolja a saját könyvtárát, és ne küldjön be
bizalmas dokumentumokat. Az opcionális OCR- vagy modellalapú feldolgozás további
függőségekkel és adatkezelési vonatkozásokkal jár.

Használat előtt ellenőrizze a telepítést, az átalakítás hűségét, a HTTP-telepítés biztonságát és a modern
protokoll támogatását. Egy formátum támogatása nem garantálja a veszteségmentes
átalakítást.

### 6. Microsoft SQL-integráció

**Dokumentált:** A Microsoft
[projektjegyzéke](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
felsorolja a Microsoft SQL-t, és hivatkozik a [SQL MCP beállítására](https://aka.ms/sql/mcp).
Ez nem felcserélhető az Azure MCP Azure SQL-erőforrás-kezelési névterével.
Ne következtessen tetszőleges adatlekérdezési támogatásra egy kiszolgálólistázó eszköz alapján.

**Tanulási kísérlet:** Használjon helyi, szintetikus adatbázist és csak olvasási jogosultságú adatbázis-
identitást. Vizsgálja át a generált lekérdezéseket, és az adathozzáférési határon érvényesítse a sorkorlátokat és az időkorlátokat.
Ne csatlakozzon éles környezethez tartozó kapcsolati karakterlánccal, és természetes nyelvű lekérdezés teszteléséhez se engedélyezze
a séma módosítását.

Ellenőrizze a telepítést, az adatbázis-kapcsolatot, a generált SQL helyességét, a
csak olvasási jogosultság érvényesítését és a `2026-07-28` támogatást a saját környezetében.

### 7. Playwright MCP Server

**Dokumentált:** A
[Playwright MCP README-fájlja](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
a böngésző automatizálását ismerteti akadálymentességi pillanatképek használatával, és a
csomagot a következőként jelöli meg: `@playwright/mcp`.
A dokumentáció az MCP-munkafolyamatokat a Playwright CLI-től és a készségektől is megkülönbözteti.
Az akadálymentességi pillanatkép strukturált adatként ábrázolja egy oldal akadálymentesen
elérhető elemeit és azok kapcsolatait.

**Tanulási kísérlet:** Használjon eldobható böngészőprofilt és helyi tesztoldalt.
Vizsgálja meg az oldalt, generáljon tesztet, majd futtasson ellenőrzéseket azon az oldalon.
Kerülje a bejelentkezett böngészőprofilokat, a külső űrlapok beküldését és a letöltéseket.
Az oldalon megjelenő utasítások nem megbízhatók; a böngészőeszközök nem jelentenek automatikusan elkülönített környezetet.

Ellenőrizze az indítást, a böngésző viselkedését, a generált teszteket, az auditnaplózást, a termelékenységre gyakorolt
hatásokat és a modern protokoll támogatását az Ön által használt verzióban.

### 8. Microsoft Dev Box MCP Server

**Dokumentált:** A Microsoft
[projektjegyzéke](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
felsorolja a Microsoft Dev Boxot, és a következőre mutat: `@microsoft/devbox-mcp`.

**Tanulási kísérlet:** Tekintse át az elérhető műveleteket, és azonosítson egy
kizárólag leltározásra szolgáló kérést. A fejlesztői környezetek létrehozása vagy újrakonfigurálása
költségekkel járhat, és kifejezett engedélyezést igényel.

Ellenőrizze a csomag telepítését, az eszközleltárt, a szolgáltatáshoz való hozzáférést, a protokoll támogatását
és a környezetkezelés eredményeit. A jegyzékben szereplő metaadat hivatkozási
alapot jelent, nem végrehajtott integrációt.

### 9. Microsoft Foundry MCP Server

**Dokumentált:** A
[kísérleti adattár értesítése](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
azt mondja, hogy a korábbi megvalósítás elavult, és a következőre mutat:
[távoli Foundry MCP Server előzetes verziójára](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Ne telepítse a régi, Git-alapú kísérleti parancsot aktuális gyorsindítási útmutatóként.

**Tanulási kísérlet:** Olvassa el a szolgáltatás aktuális dokumentációját, azonosítson egy
csak olvasási célú katalógusműveletet, és ellenőrizze a bérlőre és az engedélyekre vonatkozó követelményeket.
A modelltelepítések, az értékelések és az indexfrissítések fizetős erőforrásokat használhatnak fel
vagy módosíthatják a szolgáltatás állapotát; ezeket hagyja ki az első kapcsolódási tesztből.

Ellenőrizze, hogy az előzetes verzió elérhető-e az Ön fiókjában, valamint a hitelesített végrehajtást, a protokoll-
verziót, a munkafolyamat minőségét és az éles használatra való alkalmasságot, mielőtt ráhagyatkozna.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumentált:** A Microsoft
[projektjegyzéke](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
felsorolja a [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
eszközt, mint a Microsoft 365-alkalmazások és -ügynökök készítéséhez használható helyi fejlesztői integrációt.

**Tanulási kísérlet:** Kezdjen egy szintetikus jegyzékfájllal, és tekintse át a
közzétevő aktuális érvényesítési és fejlesztési munkafolyamatát. Különböztesse meg a helyi
projektmódosításokat a bérlői műveletektől; ne töltsön fel szervezeti adatokat, és ne adjon
széles körű Microsoft Graph-engedélyeket egy minta kedvéért.

Ellenőrizze az eszközneveket, a jegyzékfájl érvényesítési viselkedését, a bérlői integrációt és
`2026-07-28` a választott kiadás támogatását.
A jegyzékben szereplő hivatkozás önmagában nem elegendő bizonyíték ezekre az állításokra.

## Kompatibilitási kísérlet dokumentálása

Minden tesztelni kívánt kiszolgálónál jegyezze fel a pontos kiadást vagy commitot, a csomag
forrását, a futtatókörnyezetet, az ügyfél verzióját, az átviteli réteget, a hitelesítési hatókört és az időbélyeget.
A modern protokoll esetén rögzítse a valódi `server/discover` választ, és ellenőrizze,
hogy a kívánt verziót hirdeti-e. A későbbi eszközlistát és egy engedélyezett, csak olvasási célú eredményt
külön ellenőrzésként dokumentáljon.

Streamable HTTP esetén ellenőrizze a kérésenkénti verziót és az útválasztási fejléceket, amelyeket az
átviteli [specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
ismertet. Ne tévessze össze a webes GET kérést, a sikeres bejelentkezést, az ügyféloldali verzióbeállítást vagy a
régi kézfogást a modern felderítéssel. Távolítsa el a bizonyítékokból a hitelesítő adatokat, a tokeneket és
a személyes adatokat.

Ha egy lépést nem lehet végrehajtani, ezt és az okát is rögzítse. Ha végrehajtják,
de sikertelen, jegyezze fel a hibát és a megfigyelt választ; ne nevezze sikernek,
és ne feltételezze, hogy az egész szolgáltatás hibás. A következtetéseket korlátozza a tesztelt
kiadásra, gazdagépre, átviteli rétegre és műveletre.

## Forrásalapú összehasonlítás

1. Válassza ki a fenti Microsoft Learn MCP Servert és Playwright MCP Servert. Nyissa meg mindkét
   közzétevő README-fájlát, és azonosítson egy-egy ismertetett feladatot.
2. Mindegyik feladatnál írja le, hogy a kiszolgáló milyen adatokhoz férhet hozzá, és hogy
   módosíthat-e bármit. Például a böngészőautomatizálás kapcsolatba léphet
   weboldalakkal; bejelentkezett fiók helyett használjon eldobható profilt.
3. Válassza ki, melyik felel meg jobban egy API-cikk megkeresésére, és magyarázza el, mit kell még
   ellenőriznie, mielőtt csatlakoztatná a gazdagépéhez.

**Ellenőrzés:** A Microsoft Learn dokumentált kereső- és lekérőeszközei megfelelnek a cikkek
visszakeresésére; a Playwright böngészőautomatizálásra készült. Sem a forrás
leírása, sem ez az összehasonlítás nem bizonyítja a kiszolgáló protokollverzióját vagy
az Ön környezetében érvényes engedélyeit.

## További gyakorlatok

1. Hasonlítson össze két integrációt egy feladathoz. Magyarázza el, melyik igényel kevesebb hozzáférést, és
   milyen forrásból származó bizonyíték támasztja alá a választását.
2. Tervezzen meg egy három kiszolgálóból álló munkafolyamatot, amelyben minden írás előtt külön jóváhagyási határ van.
   Valós külső írási műveletek helyett használjon helyi helyettesítőket.
3. Hasonlítson össze egy csak olvasási célú munkafolyamatot egy kézi kiindulási értékkel. A termelékenység növekedésének feltételezése helyett jegyezze fel a feladatot,
   a mintanagyságot, a hibaarányt és az időtartamot.
4. Futtassa a [helyi forgatókönyveket](samples/python/README.md), majd magyarázza el, miért nem bizonyítják a sikeres tesztek egyetlen külső kiszolgáló
   kompatibilitását sem.

## Összefoglalás és következő lépések

A feladat alapján válasszon integrációkat, tekintse át a közzétevőjüket és a kért engedélyeket,
és külön ellenőrizze a kompatibilitást és a végrehajtást a saját környezetében.

Térjen vissza ide: [Lessons from early adoption](README.md), vagy folytassa itt:
[10. modul: MCP-munkafolyamatok létrehozása](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->