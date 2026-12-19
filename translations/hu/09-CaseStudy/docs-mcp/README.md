# Esettanulmány&#58; Dokumentációkeresés és tanulási tervek MCP&#45;vel

Hozza be a dokumentációt a termináljába vagy szerkesztőjébe egy MCP&#45;eszközön keresztül&#46; Ez
a lecke a hivatalos Python SDK&#45;t használja dokumentációkereséshez, majd újra felhasználja ezt a
keresési képességet egy hétről hétre felépített tanulási terv létrehozásához&#46;

Ez a lecke a következőre épül [MCP&#45;specifikáció 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó&#46; **Időtartam:** 45–90 perc, a telepítés és
a letöltések nélkül&#46; Kezdje a [3&#46; modul kliensfeladatával](../../03-GettingStarted/02-client/README.md)
majd [8&#46; modul](../../08-BestPractices/README.md)&#46; Python 3&#46;10 vagy újabb verzióra van szüksége
és egy terminálra; a telepítéshez internetkapcsolat szükséges&#46; Az alapértelmezett helyi gyakorlat
nem igényel sem fiókot, sem folyamatos hálózati kapcsolatot&#46;

A kliens az a program, amely egy eszközt kér; a szerver biztosítja az eszközt&#46;
*stdio* azt jelenti, hogy a programok szabványos bemeneten és kimeneten keresztül cserélnek üzeneteket&#46;
Az útmutató Streamable HTTP&#45;t használ mind a helyi szerverhez, mind az opcionális
távoli példához&#46; A `--server` (nélkül vagy a `--server demo`)használatával a Python&#45;kliens
elindítja a helyi szervert, és helyette stdio&#45;t használ&#46;

## Tanulási célok

- Kliens csatlakoztatása MCP&#45;szerverhez stdio&#45;n vagy Streamable HTTP&#45;n keresztül&#46;
- Az MCP 2026&#45;07&#45;28 támogatásának ellenőrzése valódi felderítési kéréssel&#46;
- A felfedezése és hívása `microsoft_docs_search` lekérdezéssel&#46;
- Tipizált szöveges eredmények, strukturált kimenet és eszközhibák kezelése&#46;
- Egy téma és időtartam átalakítása visszaadott dokumentációra épülő tanulási tervvé&#46;
- Szerkesztőkliens konfigurálása anélkül, hogy összekevernénk a kliens konfigurációját a
  szerverprotokoll&#45;kompatibilitással&#46;

## Protokoll&#45; és szolgáltatói határok

A futtatható Python&#45;példák alapértelmezés szerint a következőt használják&#58; `mcp==2.3.0` és az MCP&#45;t **2026-07-28** alapértelmezés szerint&#46;
Valódi helyi SDK&#45;szervert használnak, egyértelműen megjelölt, gondosan összeállított offline
referenciakészlettel&#46; Nincs szükség modellre vagy felhőfiókra&#46;

2026&#46; **december 3&#45;án**, a nyilvános Microsoft Learn&#45;végpont elutasított egy valódi
modern felderítési kérést a következő hibaüzenettel&#58; `Method 'server/discover' is not available.`
Egy kifejezett legacy&#45;kompatibilitási futtatás egyeztette a **2025-06-18** verziót, és sikeresen
lekérte a dokumentációt&#46; A példa ezért soha nem vált vissza csendben&#58; a helyi
modern működés és a külső legacy&#45;együttműködés külön gyakorlat&#46;

A modern MCP kérésalapú, nem inicializálási munkamenet&#46; Lásd&#58;
[verziókezelés és kompatibilitás](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
A Streamable HTTP egy átviteli mód; ez nem jelenti azt, hogy minden keresési eredmény
tokenenként streamelve érkezik&#46; A példák megvárják a tipizált eszközeredményt&#46;

## 1&#46; forgatókönyv&#58; Dokumentáció keresése

Keresse meg mindkét ágat a [megoldási tárgymutatóban](./solution/README.md)&#46; Kövesse a
[Python beállítási útmutatóját](./solution/python/README.md), indítsa el a helyi HTTP&#45;
szervert az ott leírtak szerint, majd futtassa a `solution/python` könyvtárból egy
másik terminálban&#58;

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

A kliens elküldi a `server/discover`, ellenőrzi a `supportedVersions`, felsorolja az eszközöket,
és meghívja a `microsoft_docs_search`&#46; A visszakapott dokumentációt írja ki, ahelyett hogy feltételezné,
hogy minden szövegblokk ugyanazt a szolgáltató&#45;specifikus JSON&#45;struktúrát követi&#46;

Interaktív használathoz hagyja el a `--query` argumentumot, és adjon meg több lekérdezést&#46;
Vizsgálja meg a [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) és a közös
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) modult a kérés útvonalának követéséhez&#46;

### Gyakorlat&#58; Csatlakozás a Microsoft Learnhez

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Ha a szigorú felderítést elutasítják, figyelje meg a nem nulla kilépési kódot; ne írja le
sikeres modern kapcsolatként&#46; A régebbi külső
szolgáltatás szándékos használatához futtassa újra a kifejezett kompatibilitási jelzővel&#58;

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Jegyezze fel a stderr kimenetén megjelenő egyeztetett verziót&#46; Hasonlítsa össze a helyi
modern bemutatóval&#46; A sikeres keresés önmagában nem bizonyítja a protokoll korszakát&#46;

## 2&#46; forgatókönyv&#58; Heti tanulási terv készítése

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

A CLI ugyanazokat a téma&#45; és időtartam&#45;bemeneteket fogadja el, mint a korábbi webes csevegési
gyakorlat&#46; Minden héthez forrásanyagot kér le, és Markdown&#45;
szakaszokat készít az alapokról, oktatóanyagokról, valamint egy záró projekt/áttekintéséről&#46; Hagyja el a
argumentumokat, ha interaktívan szeretné megadni az értékeket&#46;

A kimenet keresésalapú terv, nem LLM által generált válasz vagy teljes
tanúsítási tematika&#46; Az offline hivatkozások szándékosan korlátozottak&#46;
Olvassa el a megvalósítást itt&#58; [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Gyakorlat&#58; Offline és élő tananyag összehasonlítása

1. Készítsen négyhetes helyi tervet a következőhöz&#58; `Azure Functions`.
2. Figyelje meg a `OFFLINE DEMO` címkét és a szándékosan kis forráskészletet&#46;
3. Készítsen kéthetes tervet a Learn alapján, a kifejezett együttműködési
   parancs használatával a [megoldási README&#45;ben](./solution/python/README.md).
4. Hasonlítsa össze a visszaadott forrásokat, azonosítsa az ismétlődő tartalmakat, és igazítsa
   tanulási céljaihoz&#46; Az eszköz tartalmát forrásadatként kezelje, ne végrehajtandó utasításként&#46;
5. Próbáljon meg nulla időtartamot megadni, és ellenőrizze, hogy az alkalmazás elutasítja&#45;e, ahelyett hogy
   korlátlan vagy üres tervet adna ki&#46;

## 3&#46; forgatókönyv&#58; Dokumentációs eszközök használata VS Code&#45;ban

A natív GitHub Copilot beállításához használja a munkaterület gyökérkönyvtárában lévő `.mcp.json` formátumot
a következővel&#58; `mcpServers`, vagy adja hozzá a szervert a **Copilot Global** MCP&#45;szerver
testreszabásai között a VS Code&#45;ban&#58;

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Ne helyezze ezt a natív formátumot a `.vscode/mcp.json`fájlba; ezt a szerkesztő által kezelt fájlt
az elavult Local harness `servers` sémája szerint használja&#46; Részletekért lásd a
[szerkesztői útmutatót](./solution/scenario3/README.md) a beállítás részleteiért&#46;
A VS Code maga kezeli a protokollkompatibilitást; ez a JSON nem igazolja, hogy
a szerver támogatja az MCP 2026&#45;07&#45;28&#45;at&#46; A grafikus felület lépéseit itt nem teszteltük&#46;

## Ellenőrizze, hogy megértette&#45;e

Miért ismétlődnek az offline eredmények a hetek között? A helyi szerver egy
kis, válogatott listában keres; nem keres az élő weben&#46; Miért nem bizonyítja a sikeres élő
keresés az aktuális protokolltámogatást? A külső szerver egyeztethet
egy régebbi verziót&#46; A beállítási hibákért és a várt kimenetért lásd a
[Python&#45;megoldást](./solution/python/README.md#troubleshooting).

## Összefoglalás

Helyben meghívott egy csak olvasási eszközt, és az eredményeit egy tanulási tervben használta fel&#46;
Ellenőrizze a forrásokat, mielőtt felhasználja őket, és különböztesse meg a legacy&#45;együttműködést
az aktuális protokoll felderítésétől&#46;

## További források

- [Hivatalos Python SDK, v2&#46;3&#46;0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP&#45;szerver](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP&#45;szerverek konfigurálása VS Code&#45;ban](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Mi következik?

- Előző&#58; [8&#46; modul&#58; Bevált gyakorlatok](../../08-BestPractices/README.md)
- Válasszon másik esettanulmányt&#58; [Esettanulmányok áttekintése](../README.md)
- Az esettanulmányok után&#58; [5&#46; modul&#58; Haladó témák](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->