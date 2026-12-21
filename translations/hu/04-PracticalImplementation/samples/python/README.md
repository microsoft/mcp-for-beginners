# Gyakorlati Python-kiszolgáló és -kliens

Ez a lecke a következőre épül: [MCP specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használd a CPythont `3.13.17`, a hivatalos `mcp` SDK-t `2.3.0`és a pytestet `9.2.0`.
Ez egy lehetőség a [gyakorlati megvalósítási leckében](../../README.md):
Szánj 60–120 percet a leckére, a beállítást és a letöltéseket nem számítva. Te
tudj Python-programokat futtatni, és értsd az eszközök és az erőforrások fogalmát.
Futtatni fogod a klienst, nyomon követed egy eszközhívás menetét, és megkülönbözteted a promptot a
modell válaszától.
Az SDK egy MCP-alkalmazás készítésére szolgáló könyvtár. Egy erőforrássablon
erőforráscímek egy csoportját írja le, például `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) a következő funkciókat teszi elérhetővé:

| Típus | Név vagy URI | Rendeltetés |
| --- | --- | --- |
| Eszköz | `completion` | Szimulált választ ad vissza a következőtől: `demo-model` |
| Eszköz | `add` | Két egész szám összeadása |
| Erőforrás | `models://` | A helyi bemutatómodell leírása |
| Erőforrássablon | `greeting://{name}` | Személyre szabott üdvözlés visszaadása |
| Prompt | `review_code` | Kódellenőrzési prompt összeállítása |

Nem történik kapcsolatfelvétel modell szolgáltatójával. A hőmérséklet- és tokenszám-paraméterek
szemléltető bemenetek, nem pedig tényleges modellgenerálás vagy -használat bizonyítékai.
A tokenek a modell által használt szövegrészek; a hőmérséklet általában befolyásolja,
hogy mennyire változatosak a modell válaszai. Ebben a szimulációban egyik beállításnak sincs hatása.

## Telepítés és futtatás

Ebből a könyvtárból, a használni kívánt Python-értelmezővel:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) elindítja és leállítja a saját kiszolgáló-alfolyamatát, ugyanazt a
Python-értelmezőt használva. Ne indíts el egy másik kiszolgálót külön terminálban.
JSON-t ír ki, amely tartalmazza a felismert verziót, az eszközök nevét, az összeget, a `12`,
szimulált kiegészítést, a modell leírását, az üdvözlést és az ellenőrzési promptot.
Például keresd meg a következőt: `"sum": "12"` és `"greeting": "Hello, MCP Explorer!"`.

Ha az aktiválás blokkolva van, futtasd a következőt:
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
majd `.\.venv\Scripts\python.exe client.py` aktiválás nélkül. Az alábbi tesztekhez is
ugyanezt az értelmezőt használd. Ha egy importálás sikertelen, ellenőrizd, hogy a
telepítés sikerült-e a klienst futtató értelmezőhöz.

**Windows-korlátozás:** A felderítés időtúllépés miatt megszakadt a következő Python-verzióval végzett tesztelés során:
`3.13.14` és `mcp` `2.3.0`. A fenti beállítás megszünteti a kliens kimenetének pufferelését, de az
SDK nem továbbítja a `PYTHONUNBUFFERED` beállítást a kiszolgáló-alfolyamatnak. A pufferelés megszüntetéséhez
ennél a folyamatnál kifejezetten állítsd be a következőt: `env={"PYTHONUNBUFFERED": "1"}` a
`StdioServerParameters` vagy add hozzá a következőt: `-u` a kiszolgáló parancsfájlja elé, a Python
argumentumai között. Egyik változtatás sem bizonyított megoldás a lapozási időtúllépésekre.

Ha azt szeretnéd, hogy egy másik stdio-kliens elindíthassa a kiszolgálót, állítsd be a következőt: `python server.py`.
A parancs közvetlen elindítása esetén a program MCP-üzenetekre vár a szabványos
bemeneten/és kimeneten ((stdio)). A kiszolgáló naplói a szabványos hibakimenetre kerülnek ((stderr)), soha nem a
szabványos kimenetre ((stdout)), amely a protokollüzeneteket továbbítja. Ebben a példában nincs távoli
figyelő vagy OAuth. Az OAuth egy keretrendszer, amellyel hozzáférés adható
szolgáltatásokhoz.

## Az aktuális protokoll szerinti felderítés megértése

A felderítés segítségével a kliens megtudhatja, hogy mit támogat a kiszolgáló. A kliens kiválasztja a
`mode="2026-07-28"` verziót, ezért nem használhat észrevétlenül egy régebbit.
Az SDK-ban `2.3.0`a verzió kiválasztása egy helyi felderítési
eredményt is előre kitölt. A `session.discover()` önmagában történő meghívása visszaadhatja ezt a mentett eredményt
anélkül, hogy lekérdezné a kiszolgálót. A tényleges kiszolgáló ellenőrzéséhez a kliens elküldi a következőt:
`session.send_discover`, ellenőrzi a választ és a felkínált verziót,
majd ezt a választ használja.

A további kérések tartalmazzák a protokollverziót és a kliens metaadatait,
vagyis a klienst azonosító információkat. Ebben a korszerű folyamatban nincs `initialize` /
`notifications/initialized` ilyen csere.

## A tesztek futtatása

```powershell
python -m pytest -q tests
```

Az öt ellenőrzés valódi SDK-kiszolgálókat indít, kipróbál minden funkciót, elutasítja a
nem támogatott modelleket és a hibás argumentumokat, végrehajtja mindkét dokumentált klienst,
valamint ellenőrzi a nyers stdio-eredmények metaadatait és a nem támogatott verziókra adott hibákat.
A tesztcsomag a következőket is lefedi:
[a lapozó kiszolgálót és klienst](../../pagination/README.md), beleértve az összes
oldalt, az elavult és érvénytelen kurzorokat, valamint a hiányzó erőforrásokat.

## A kiszolgáló vizsgálata

Kövesd az [Inspector CLI beállítási útmutatóját](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Hagyd aktívan a virtuális környezetet, hogy az Inspector ugyanazt az értelmezőt
és telepített SDK-t indítsa el.

## Ellenőrzés és folytatás

Keresd meg a következőt: `add` a [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) fájlban, valamint a hívását a [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Miért nem kódellenőrzés maga a `review_code` ? Promptot ad vissza; nem
hív meg modellt.

A kliens felderíti a kiszolgálót, és használja az eszközeit, erőforrásait és promptját.
A kiegészítési válasz szimulált, nem modell generálja. Térj vissza a
leckéhez, vagy próbáld ki a [gyakorlófeladatot](../../README.md#exercise) vagy próbáld ki a
[lapozást](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->