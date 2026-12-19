# Tesztelés és hibakeresés

Ez a lecke a következőhöz készült: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Becsült idő:** 45–90 perc, a beállítási idő nélkül.
**Előfeltétel:** [Inspector](../13-mcp-inspector/README.md) és a biztonsági
szakaszban ismertetett [tanulási útvonal](../README.md#your-learning-path).

**Útvonal:**
[Előző: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Következő: Telepítés](../09-deployment/README.md).

Mielőtt tesztelni kezdené az MCP-kiszolgálót, fontos megismerni a rendelkezésre álló eszközöket és a hibakeresés bevált módszereit. A hatékony tesztelés biztosítja, hogy a kiszolgáló az elvárásoknak megfelelően működjön, és segít gyorsan azonosítani, majd elhárítani a problémákat. Az alábbi szakasz az MCP-megvalósítás ellenőrzésének ajánlott módszereit ismerteti.

## Áttekintés

Ez a lecke bemutatja, hogyan válassza ki a megfelelő tesztelési módszert és a leghatékonyabb tesztelőeszközt.

A [rögzített upstream ellenőrzőcsomag](../../.github/conformance/README.md) most mindkét szerepkört teszteli: 37 kötelező kiszolgálóforgatókönyvet és 32 kötelező Python SDK-ügyfél
forgatókönyvet, negatív tesztesetekkel és megőrzött protokollszintű bizonyítékokkal. A sikeres
alapállapotot figyelembe vevő kiszolgálófeladat továbbra is jelzi az ismert hibákat; ez nem jelent hibátlan
megfelelőségi tesztet. Az ügyfél-ellenőrzőcsomag nem használ hibajegyzéket, és a dokumentált
régi mock kivétel nem júliusi protokollszintű bizonyíték.
A régi mock kivétel nem júliusi protokollszintű bizonyíték.

## Tanulási célok

A lecke végére képes lesz a következőkre:

- Különböző tesztelési módszerek ismertetése.
- Különféle eszközök használata a kód hatékony teszteléséhez.


## MCP-kiszolgálók tesztelése

Az MCP eszközöket biztosít a kiszolgálók teszteléséhez és hibakereséséhez:

- **MCP Inspector**: Parancssori eszköz, amely parancssori eszközként és vizuális eszközként is futtatható.
- **Kézi tesztelés**: Webes kérések küldéséhez használhat például curlt, de bármely HTTP-kérések küldésére alkalmas eszköz megfelel.
- **Egységtesztelés**: A kiszolgáló és az ügyfél funkcióinak teszteléséhez használhatja az Ön által választott tesztelési keretrendszert.

### Az MCP Inspector használata

Az Inspector Node.js-alapú. A `npx` parancs szükség esetén letölthet egy csomagot
ha az még nem érhető el helyben; az npm gyorsítótárazhatja a letöltött csomagot.

Az [MCP Inspector](https://github.com/modelcontextprotocol/inspector) segítségével a következőket teheti:

- **A kiszolgáló képességeinek felderítése**: Az elérhető erőforrások, eszközök és promptok automatikus felismerése
- **Az eszközök végrehajtásának tesztelése**: Különböző paraméterek kipróbálása és a válaszok valós idejű megtekintése
- **A kiszolgáló metaadatainak megtekintése**: A kiszolgáló adatainak, sémáinak és konfigurációinak vizsgálata

Készítse el a [első TypeScript-kiszolgálót](../01-first-server/solution/typescript/README.md)
majd futtassa a következő parancsot annak könyvtárából:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

A parancs elindítja az Inspectort és a kiválasztott helyi kiszolgálót. Kövesse a
megjelenített hivatkozást a webes felület megnyitásához, válassza ki a modern protokollkorszakot, majd
csatlakozzon a kiszolgáló eszközeinek, erőforrásainak és promptjainak vizsgálatához.

Az alábbi képen az Inspector 0.10.2 látható, még mielőtt csatlakozna egy helyi kiszolgálóhoz;
a jelenlegi felület eltérhet.

![Az Inspector korábbi verziója, amely egy leválasztott Node stdio-kiszolgálót mutat.](../../../../translated_images/hu/connect.141db0b2bd05f096.webp)

Ezt az eszközt CLI módban is futtathatja; ilyenkor hozzá kell adnia a `--cli` attribútumot. Íme egy példa arra, hogyan futtathatja az eszközt „CLI” módban, hogy kilistázza a kiszolgáló összes eszközét:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Ha az npm-regiszter nem találja az Inspector 2.18.0-s verzióját, használja a
[forráskódból történő összeállításra vonatkozó útmutatót](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a kizárólag CLI-t használó megoldáshoz.

### Kézi tesztelés

A kiszolgáló képességeinek Inspectorral történő tesztelése mellett egy másik, hasonló megoldás egy HTTP használatára képes ügyfél, például a curl futtatása.

A modern HTTP-kérések egymástól függetlenek. Nincs inicializálási kézfogás vagy
protokoll-munkamenet-azonosító. Indítsa el az [alapszintű hitelesítést használó TypeScript-kiszolgálót](../11-simple-auth/code/basic/typescript/README.md)
a `http://127.0.0.1:8000/mcp`címen, a `MCP_TOKEN` mindkét terminálban helyben létrehozott
titkos értékre állítva. Az alábbi Bash-példa curlt használ; PowerShellben
használja a `curl.exe` megfelelő környezeti változó szintaxisával együtt.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

A sikeres protokollszintű válaszok tartalmazzák a `resultType: "complete"`Felderítési eredmények és listák
gyorsítótár-metaadatokat is tartalmaznak, például a következőket: `ttlMs` és `cacheScope`. Az Inspector és az SDK
kényelmi metódusai normalizálhatják ezeket a mezőket: a protokoll szerződésének ellenőrzésekor
vizsgálja meg a nyers válaszokat. A nem támogatott verziók hibát adnak vissza:
`-32022`. Hiányzó hitelesítő adatok esetén HTTP 401-es válasz érkezik; az elutasított Host és Origin értékek
403-as választ eredményeznek. A példa nem tesz elérhetővé önálló GET-adatfolyamot.

A [automatizált JS/TS protokollteszt-csomaggal](../tests/javascript/README.md) ellenőrizze
ezeket a szerződéseket ismételhető módon, felhőbeli hitelesítő adatok nélkül.

### Egységtesztelés

Írjon egységteszteket az eszközeihez és erőforrásaihoz, hogy megbizonyosodjon azok elvárt működéséről. Íme néhány példa a tesztkódra.
Telepítse a [megosztott Python-tesztelési függőségeket](../tests/python/README.md),
mentse ezt a példát `test_example.py`néven, majd futtassa ugyanabban a környezetben:

```sh
python -m pytest -q test_example.py
```

Sikeres futtatás esetén egy teszt teljesül.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Az előző kód a következőket végzi:

- A pytest keretrendszert használja, amely lehetővé teszi a függvényként megírt tesztek és az assert utasítások alkalmazását.
- Létrehoz egy MCP-kiszolgálót egy `add` eszközzel.
- A `assert` utasítás segítségével ellenőrzi, hogy bizonyos feltételek teljesülnek-e.

További példákért tekintse meg a [Python SDK-listametódusok tesztjeit](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

A fenti fájl alapján tesztelheti a saját kiszolgálóját, hogy meggyőződjön a képességek megfelelő létrehozásáról.

Minden jelentősebb SDK hasonló tesztelési szakaszokat tartalmaz, ezért a választott futtatókörnyezethez igazíthatja a példákat.

### Három eszköz, három kérdés

Egyetlen eszköz sikeres eredménye nem ad választ egy másik eszköz kérdésére:

| Bizonyíték | Mire ad választ? | Mire nem ad bizonyítékot? |
| --- | --- | --- |
| Sikeres hívás az Inspector 2.18.0-ban | Eléri ez az ügyfél a kiszolgálót, és kap tőle legalább egyszer eredményt? | Melyik protokollverzió futott, vagy hogyan kezeli a kiszolgáló a hibás bemenetet |
| Egy csomag visszaállítása | Települt a rögzített SDK-verzió? | Hogy a kód a modern API-t használja, vagy sikeresen egyeztet `2026-07-28` |
| Sikeresen teljesített upstream megfelelőségi forgatókönyv | Teljesíti a kiszolgáló a specifikáció egy megnevezett követelményét? | Hogy az eszközei helyesek, vagy hogy a nem futtatott forgatókönyvek is sikeresek |

Ez az adattár rögzített upstream megfelelőségi ellenőrzőcsomagot futtat CI-ben. A
[megfelelőségi ellenőrzőcsomag útmutatója](../../.github/conformance/README.md) megadja a pontos
csomagverziót, commitot és forgatókönyveket, és tartalmaz egy szándékosan hibás
kiszolgálót, amelynek sikertelenné kell tennie a feladatot. Használja ezt mintaként a saját CI-folyamatához: rögzítse a
tesztcsomagot, jegyezze fel a lefuttatott forgatókönyveket, és tartson meg egy negatív tesztesetet.

## Ellenőrizze a tudását

Miért érdemes érvénytelen eszközargumentumot tesztelni? Ezzel ellenőrizhető, hogy az érvénytelen bemenet hibát eredményez-e,
nem pedig sikeres eredménynek tűnik.

## Összefoglalás

Interaktív felfedezéshez használja az Inspectort, a protokoll részleteihez a nyers HTTP-t,
az ismételhető ellenőrzésekhez pedig az automatizált teszteket.

## Példák 

- [Java-kalkulátor](../samples/java/calculator/README.md)
- [.NET-kalkulátor](../samples/csharp/README.md)
- [JavaScript-kalkulátor](../samples/javascript/README.md)
- [TypeScript-kalkulátor](../samples/typescript/README.md)
- [Python-kalkulátor](../samples/python/README.md)

## További források

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Mi következik?

- Következő: [Telepítés](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->