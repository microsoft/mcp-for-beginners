# A 03. modul Python-példáinak ellenőrzése

Ez a lecke a következőt célozza meg: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használja a CPythont **3.13.17** és az MCP Python SDK-t. **2.3.0**.

## Amit megtanul

Használja ezt az opcionális, középhaladó szintű referenciaanyagot a
[Tesztelés és hibakeresés](../../08-testing/README.md).
Ez beleszámít a lecke 45–90 perces időbecslésébe, a beállítási idő nélkül.
Lefuttatja a Python-példák ellenőrzéseit, és megkülönbözteti a valódi MCP-forgalmat a
szimulált szolgáltatói válaszoktól.

## Előfeltételek

Végezze el a [Első Python-szerver](../../01-first-server/solution/python/README.md)
leckét, és olvassa el a [02. modult](../../../02-Security/README.md) az engedélyezési
példák előtt. Az ügyfelekkel, eszközökkel és átviteli módokkal kapcsolatos ismeretek felfrissítéséhez tekintse meg az
[Alapfogalmak](../../../01-CoreConcepts/README.md)című részt. A repository gyökérkönyvtárában kezdje, aktiválva az első szerverről szóló lecke virtuális környezetét. Futtassa a következőt:
az értelmező ellenőrzéséhez.
`python --version` a környezet ellenőrzéséhez.

## Hogyan működnek az ellenőrzések

Egy *tesztfixture* előkészíti a tesztet, majd utána elvégzi a takarítást. Ezek a fixture-ök
szervereket indítanak el a helyi gépen, és ideiglenes aláírókulcsokat hoznak létre. A modell
szolgáltatója szimulált; az MCP-szerverekhez intézett kérések valósak. Nincs szüksége
felhőfiókra vagy hozzáférési tokenre.

## A tesztcsomag futtatása

### 1. lépés: A tesztcsomagok telepítése

Az aktív környezetben futtassa a következőt:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 2. lépés: Mindkét tesztkészlet futtatása

Adja át mindkét könyvtárat a pytestnek, hogy ellenőrizze a példákat és a számológépet is:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

A sikeres futás végén a pytest által jelzett `passed` darabszám és nulla hiba látható. Ha
a pytest nem tud importálni egy csomagot, használja a `python -m pip --version` parancsot a
környezet ellenőrzéséhez, mielőtt megismétli az 1. lépést. Ha egy teszt hibázik, futtassa újra a 2. lépést ezzel:
`-x` az első hibánál való leálláshoz és a hiba nevének megtekintéséhez.

## A mintakönyvtárak lefedettsége

Az alábbi útvonalak mindegyike ehhez képest relatív: `03-GettingStarted`. A tokenekkel kapcsolatos terminológiáért
(tekintse meg a JWT-ről és az ellenőrzéséhez használt nyilvános kulcsokról szóló)részt:
[Egyszerű hitelesítés](../../11-simple-auth/README.md).
Az MRTR jelentése: [több oda-vissza fordulós kérés][mrtr]: a
szerver további bemenetet kérhet az ügyfelétől.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Mintakönyvtár | Lefedettség |
| --- | --- |
| `01-first-server/solution/python` | Felderítés, mindkét eszköz és egy sablon |
| `02-client/solution/python` | Az ügyfél a saját könyvtárán kívülről indul; opcionális kódkeresés stdio-n keresztül |
| `03-llm-client/solution/python` | Eszközeredmény visszaadása egy szimulált modellnek |
| `05-stdio-server/solution/python` | Négy eszköz és érvénytelen argumentumok |
| `06-http-streaming/solution/python` | Folyamatjelzés, útválasztás és HTTP-fejlécek |
| `10-advanced/code/python` | Eszközdefiníciók, érvényesítés és ügyfél |
| `11-simple-auth/code/basic/python` | Tokenellenőrzés és `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Tokengenerálás; nincs MCP-szerver |
| `11-simple-auth/solution/python` | Tokenellenőrzés és `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer fejléc, eszközlista és jóváhagyási metaadatok egy helyi helyettesítővel; nincs Azure |
| `samples/python` | Számológépeszközök, nullával való osztás és ügyfél |

Néhány példa közös segédfüggvényeket használ: a két hitelesítési példa ugyanazokat a
tokenellenőrzéseket használja.
A 2. lépésben futtassa mindkét útvonalat, hogy a közös kódot és
a számológépet is kipróbálja. A tesztcsomag emellett lefordítja néhány kiválasztott lecke Python-kódrészleteit,
és offline futtatja a tesztelési példát, valamint a Toolkit számológépét.

## Protokoll- és biztonsági ellenőrzések

A felderítés lekérdezi a szervertől, hogy mit támogat. Az ügyfelek rögzítik a `mode="2026-07-28"`,
valós `server/discover` használatával, a következővel
`client.session.send_discover("2026-07-28")`érvényesítik `DiscoverResult`és
átveszik azt. Ebben az SDK-ban a `session.discover()` önmagában a rögzített mód által telepített szintetikus
automatikus visszaesés a régi működésre és egy
szintetikus eredmény nem bizonyítja a modern támogatást.
Más tesztek közvetlenül vizsgálják az üzeneteket. Ellenőrzik az eredmény típusát,
az eredmények újrafelhasználhatóságát, azt, hogy az ismételt eszközlisták ugyanabban a
sorrendben maradnak-e, valamint azt, hogy egy nem támogatott verzió a következőt adja-e vissza: `-32022`.
A tesztek az eszközöket, az erőforrásokat és az erőforrássablonokat is vizsgálják. Ezek a
szerverek nem kínálnak promptokat.

A HTTP-ellenőrzésekhez olyan POST-kérések szükségesek, amelyek verziója,/metódusa/és neve megfelel a metaadatoknak, továbbá nem használhatók
régi inicializálás, munkamenet-fejlécek vagy önálló GET-folyam.
Az engedélyezési tesztek megkülönböztetik a hiányzó vagy érvénytelen hitelesítő adatokat (401)
azoktól, amelyek nem jogosítanak fel a művelet végrehajtására (403). Emellett
ellenőrzik az aláírásokat, a lejáratot, valamint a token kibocsátóját és címzettjét.
Az MRTR-tesztek a következőt használják: [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), egy kizárólag tesztelésre szolgáló
adatbekérő szervert, az eltávolított Sampling-példák helyett. Valós stdio- és HTTP-hívásokat, jóváhagyást,
elutasítást,/megszakítást, manipulálást, lejáratot,/megváltoztatott argumentumokat, az eszközök és hívók közötti folytatás elutasítását, valamint
azonos kérések ismételt végrehajtását vizsgálják. A hitelesített alany tesztje továbbra is a hitelesítési megoldás valódi JWT-
ellenőrzőjét használja.
a hitelesítési megoldásból.

## Korlátok

A tesztcsomag nem ellenőriz valódi modell-szolgáltatót, bejelentkezést vagy telepítést.
A tesztfixture memóriában tárolja a rekordokat; újraindításkor ezek elvesznek.
A lezárt állapot nem akadályozza meg, hogy egy azonos kérés ismételt végrehajtása újabb
rekordot hozzon létre. Éles környezetben a módosításokhoz tartós, hívóhoz kötött idempotencia és
műveletenkénti engedélyezés szükséges. A fixture nem telepítési példa.

További olvasnivaló: [az SDK hivatalos tesztelési útmutatója](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
és [engedélyezés](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Ellenőrizze, mit értett meg

Ha sikeres egy modell-ügyfélteszt, melyik útvonalat ellenőrizte? A szimulált modell
kérhet egy eszközt, és annak eredményét egy valódi MCP-ügyfélen és
szerveren keresztül kaphatja meg. Az élő szolgáltatói fiókját nem tesztelte.

## Összefoglalás és következő lépés

A helyi ellenőrzésekkel szolgáltatónak küldött adatok nélkül próbálhatja ki az eszközöket, az átviteli módokat és az engedélyezést.
Térjen vissza a
[Tesztelés és hibakeresés](../../08-testing/README.md) részhez, hogy megtervezze a saját ellenőrzését.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->