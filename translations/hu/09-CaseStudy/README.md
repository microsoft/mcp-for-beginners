# Az MCP működés közben: valós esettanulmányok

[![Az MCP működés közben: valós esettanulmányok](../../../translated_images/hu/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(A lecke videójának megtekintéséhez kattintson a fenti képre)_

A modellkontextus-protokoll (MCP) átalakítja, hogyan lépnek kapcsolatba az MI-alkalmazások az adatokkal, eszközökkel és szolgáltatásokkal. Ez a rész valós esettanulmányokat mutat be, amelyek az MCP gyakorlati alkalmazásait szemléltetik különböző vállalati helyzetekben.

## Áttekintés

Ez a rész konkrét példákat mutat be az MCP megvalósításaira, kiemelve, hogyan használják a szervezetek ezt a protokollt összetett üzleti kihívások megoldására. Az esettanulmányok áttekintésével betekintést nyerhetsz az MCP sokoldalúságába, skálázhatóságába és valós helyzetekben nyújtott gyakorlati előnyeibe.

Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A külső kiszolgálók más verziót is támogathatnak; csatlakozás előtt ellenőrizd a kompatibilitást
a helyi dokumentációs példa a megadott verziót támogatja.

## Útvonalad az esettanulmányok között

A(z) [8. modul](../08-BestPractices/README.md)után kezdd a
[dokumentációs esettanulmánnyal](./docs-mcp/README.md): az offline gyakorlathoz Pythonra van szükség,
de felhőfiókra nincs. Ezután válassz egy számodra érdekes esetet. A többi eset
elsősorban tervezési vizsgálat; az opcionális, éles szolgáltatásokat használó munkafolyamataikhoz
külső szolgáltatásokra van szükség, és költségekkel járhatnak.

| Eset | Mire fogsz gyakorlatot szerezni | Szint és időtartam |
|---|---|---|
| [Dokumentáció lekérése](./docs-mcp/README.md) | Futtass egy helyi klienst, és hasonlítsd össze az offline eredményeket az éles dokumentációval. | Középhaladó, 45–90 perc |
| [Utazási ügynökök](./travelagentsample.md) | Kövess végig egy kérést egy alkalmazáson és az MCP-eszközökön keresztül. | Középhaladó, 20–40 perc |
| [Azure DevOps és YouTube](./UpdateADOItemsFromYT.md) | Tervezz meg egy jóváhagyott, verzióellenőrzött frissítést. | Középhaladó, 20–40 perc |
| [API Management](./apimsample.md) | Tegyél elérhetővé eszközként egy REST-műveletet, és mérlegeld a hozzáférés-vezérlési lehetőségeket. | Középhaladó, 20–40 perc |
| [Közösségi tartalmak közzététele](./publora-social-publishing.md) | Tervezz védőintézkedéseket egy olyan eszközhöz, amely külső adatokat módosít. | Középhaladó, 20–40 perc |
| [GitHub MCP-katalógus](#7-github-mcp-registry--accelerating-agentic-integration) | Értékelj egy integrációt, mielőtt megbízol benne. | Középhaladó, 20–40 perc |

A becslések nem tartalmazzák a telepítést, a letöltéseket, a fiókbeállítást és a felhő-erőforrások
üzembe helyezését. A jegyzék a navigációt segíti, nem egy további, időzített lecke.
Kezdés előtt végezd el a kiszolgálóval és klienssel kapcsolatos alapgyakorlatokat a
[3. modulban](../03-GettingStarted/README.md) és tekintsd át a
[biztonságot](../02-Security/README.md). Az MCP- *gazda* az az alkalmazás, amely
MCP-klienst használ a kiszolgálóval való kommunikációhoz; egy *eszköz* olyan művelet, amelyet a
kiszolgáló tesz elérhetővé. Ismételd át az [alapfogalmakat](../01-CoreConcepts/README.md) .

## Fő tanulási célok

Az esettanulmányok áttekintésével a következőkre leszel képes:

- Megérteni, hogyan alkalmazható az MCP konkrét üzleti problémák megoldására
- Megismerni a különböző integrációs mintákat és architekturális megközelítéseket
- Felismerni a vállalati környezetben történő MCP-megvalósítás bevált gyakorlatait
- Betekintést nyerni a valós megvalósítások során felmerülő kihívásokba és megoldásokba
- Lehetőségeket azonosítani hasonló minták saját projektekben való alkalmazására

## Kiemelt esettanulmányok

### 1. [Azure AI-utazási ügynökök – referencia-megvalósítás](./travelagentsample.md)

Kövesd végig egy utazással kapcsolatos kérést az alkalmazás vezérlőjén és a külön
üzemeltetett MCP-eszközökön keresztül. A vezérlő összehangolja az ügynököket; az MCP biztosítja az
ügyfél és a kiszolgáló közötti eszközkapcsolatot.

### 2. [Azure DevOps-elemek frissítése YouTube-adatok alapján](./UpdateADOItemsFromYT.md)

Tervezz meg egy Azure DevOps-munkaelem jóváhagyott frissítését egy YouTube-megtekintési
szám alapján. Írás előtt ellenőrizd a forrást, a darabszámot, az időbélyeget és az elem verzióját.

### 3. [Dokumentáció lekérése valós időben MCP-vel](./docs-mcp/README.md)

Futtass Python-klienst egy helyi, válogatott dokumentációs kiszolgálóval. Opcionálisan
hasonlítsd össze az eredményt egy éles Microsoft Learn-kereséssel, kifejezetten megadott örökölt
kompatibilitással.

### 4. [Interaktív tanulási terv generálása MCP-vel](./docs-mcp/README.md)

Ugyanabban a dokumentációs esetben adj meg egy témát és időtartamot, hogy a keresési eredményekből heti
részeket állíts össze. A kimenet nem LLM által generált válasz, és nem
ellenőrzött tanúsítási tematika.

### 5. [Dokumentáció a szerkesztőben, MCP-kiszolgálóval a VS Code-ban](./docs-mcp/README.md)

Ugyanahhoz a dokumentációs esethez opcionális VS Code-bemutató is tartozik. Állítsd be
a távoli kiszolgálót, kérj csak olvasható keresést, és ellenőrizd a forrásokat.

### 6. [APIM MCP-kiszolgáló létrehozása](./apimsample.md)

Válassz ki egy API-műveletet, amelyet eszközként teszel elérhetővé, és mérlegeld a hozzáférés-vezérlési lehetőségeket.
Egy opcionális bemutató az Azure API Managementet használja ((APIM),)amely költségekkel járhat.

### 7. [GitHub MCP Registry — az ügynökalapú integráció felgyorsítása](https://github.com/mcp)

A GitHub MCP-katalógus segít kiszolgálóintegrációkat találni.

#### Áttekintés
A kiszolgálók külső eszközökhöz és adatokhoz kapcsolják az alkalmazásokat. Egy katalógus segíthet
lehetséges jelölteket találni, de nem igazolja a biztonságosságukat vagy kompatibilitásukat.

#### A probléma leírása
A kiszolgálók közzétevőjükben, engedélyeikben, minőségükben és a támogatott protokollverzióban is eltérnek.
Egy ismeretlen integrációt csatlakoztatás előtt felül kell vizsgálni.

#### Megoldásarchitektúra
Vizsgáld meg a bejegyzést, a közzétevő forrását és a beállítási utasításokat. Csatlakoztatás előtt ellenőrizd
a kért engedélyeket és a klienseddel való kompatibilitást.

#### Lehetséges előnyök
A bejegyzések megkönnyíthetik a konfigurációs részletek megtalálását. Kiindulópontként
szolgálnak az értékeléshez, nem pedig ajánlásként.

#### Stratégiai érték
Rögzítsd az ellenőrzött verziót és engedélyeket, hogy valaki más is
megismételhesse az értékelést.

#### Próbáld ki: egy bejegyzés értékelése

Nyisd meg a [GitHub MCP-katalógust](https://github.com/mcp), válassz ki egy bejegyzést,
és jegyezd fel a közzétevőt, a forráskódtárat, a kért engedélyeket és a
dokumentált protokollverziót. Ehhez a gyakorlathoz ne telepítsd. Ha ezek közül bármelyik
adat hiányzik, jelöld ismeretlenként, és csatlakoztatás előtt tekintsd át a közzétevő
dokumentációját. A katalógusbejegyzés a keresést segíti, de nem
bizonyítja, hogy a kiszolgáló biztonságos vagy egy adott protokollverziót támogat.

### 8. [Közzététel közösségi hálózatokon ügynökkel](./publora-social-publishing.md)

Ez az esettanulmány egy **írásra képes, távoli MCP-kiszolgálót** vizsgál meg – olyat, amelynek eszközei
külső műveleteket hajthatnak végre –, a közösségi tartalmak közzétételét használva kidolgozott példaként. A
valós bejegyzés közzététele nélkül vizsgálja meg a piszkozatot, az emberi jóváhagyást és az ütemezést.

Vedd figyelembe a jogosultságkezelést, az emberi jóváhagyást, a biztonságos újrapróbálkozást és az elkülönített tesztelést.
Az eszköz megjegyzései útmutatást adnak, de nem érvényesítik az engedélyeket.

## Összegzés

Ezek az esetek az MCP különböző felhasználási módjait mutatják be: dokumentáció olvasását,
meglévő API-k összekapcsolását és olyan munka összehangolását, amely külső adatokat módosíthat. A
mintákat kiindulópontként használd, ne a gyártási érettség tanúsítványaként.
Ellenőrizd a kiválasztott protokollverziót, SDK-t, szolgáltatói viselkedést és jogosultságkezelést
abban a környezetben, amelyben az egyes integrációkat futtatni kívánod.

## További források

- [Azure AI-utazási ügynökök GitHub-adattára](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP-eszköz](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP-eszköz](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP-kiszolgáló](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — az ügynökalapú integráció felgyorsítása](https://github.com/mcp)
- [MCP-közösségi példák](https://github.com/microsoft/mcp)

## Ellenőrizd a tudásodat

Válassz ki egy esetet, és magyarázd el, melyik alkalmazás hangolja össze a munkát, melyik
művelet MCP-eszköz, és milyen engedélyre van szüksége az eszköznek. Például a
dokumentációs esetben a Python-kliens egy csak olvasható keresőeszközt hív meg; a
kiszolgáló nem hangolja össze a tanulási tervet.

## Mi következik?

- Előző: [8. modul: Bevált gyakorlatok](../08-BestPractices/README.md)
- Kezdés: [Dokumentáció lekérése](./docs-mcp/README.md)
- Az esettanulmányok után: [5. modul: Haladó témakörök](../05-AdvancedTopics/README.md)
- Opcionális későbbi labor: [10. modul: MI-munkafolyamatok](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->