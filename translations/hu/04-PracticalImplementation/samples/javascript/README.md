# Gyakorlati JavaScript-kiszolgáló

Ez a lecke a következőre épül: [az MCP-specifikáció 2026-07-28-as verziója](https://modelcontextprotocol.io/specification/2026-07-28).

Használd a Node.js-t `26.14.0`, `@modelcontextprotocol/server` és a tesztklienset `2.4.0`,
valamint a Zodot `4.6.7`. Ez az egyik lehetőség a
[gyakorlati megvalósítási leckében](../../README.md), becsült időtartama 60–120
perc, a beállítás és a letöltések nélkül. Ismerd az alapvető JavaScriptet és az MCP-eszközöket.
Elindítod a szervert, kipróbálsz egy eszközt és egy erőforrást, valamint megállapítod, mely
válaszok szimuláltak.
Az SDK a szerver felépítéséhez használt könyvtár. Az erőforrássablon változó részt tartalmazó címeket határoz meg; a sémaellenőrzés azt vizsgálja, hogy az eszköz argumentumai
megfelelő formátumúak-e. A monitorozási esemény olyan üzenet, amelyet a program azért bocsát ki,
hogy rögzítse, mi történt.
Az SDK a szerver létrehozásához használt könyvtár. Az erőforrássablon változó részt tartalmazó címeket határoz meg; a sémaellenőrzés azt vizsgálja, hogy az eszköz argumentumai

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) egy kiegészítési eszközt, egy sablonozott
`search://{query}` erőforrást, sémaellenőrzést és helyi monitorozási eseményeket mutat be.
A modellazonosító `demo-model`: a válaszok, a tokenszámok és a késleltetések
szimuláltak. Nem lép kapcsolatba semmilyen AI- vagy keresésszolgáltatóval, és ez nem folyamatos adatfolyamú
generálási példa. A tokenek a modell által használt szövegrészletek; ebben a példában a
tokenszámok szimuláltak, nem a modellhasználat mérései.

## Telepítés és futtatás

Ebből a könyvtárból:

```powershell
npm ci
npm start
```

A szerver egy kliensre vár a szabványos bemeneten/és kimeneten (stdio). Ne írj be
shellparancsokat. A naplók a szabványos hibakimenetre (stderr)kerülnek; a szabványos kimenet
(stdout) az MCP-üzenetek számára van fenntartva.
A szerver leállításához nyomd meg a Ctrl+C billentyűkombinációt. Ha Inspector nélkül szeretnéd kipróbálni, állítsd le,
majd futtasd az alábbi közös tesztcsomagot; a tesztcsomag elindítja a saját szerverét.

A megvalósítás az SDK `registerTool` és `registerResource`
metódusait használja. `serveStdio` elindítja a kommunikációt a jelenlegi protokoll használatával, és
elutasítja a régebbi kapcsolódási módokat. A támogatott verziók puszta felsorolása önmagában
nem választja ki az üzenetek küldésének módját.

## A közös protokolltesztek futtatása

A tesztcsomag elindítja ezt a szervert és a lefordított TypeScript-változatot is:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

A felderítés révén a kliens megismerheti a szerver által támogatott funkciókat. A négy teszt
a tényleges felderítést, a kiegészítési eszközt, az érvénytelen modellbemenetet,
az erőforrássablonokat és -beolvasásokat, az egységes eszközlistázást, a kérések és
a gyorsítótár metaadatait, a nem támogatott verziókat, valamint a régebbi kézfogások hiányát vizsgálja. A gyorsítótár
metaadatai azt írják le, hogy egy eredmény eltárolható és újra felhasználható-e.
A hivatalos SDK-t és nyers stdio-üzeneteket használják, nem egy protokollt utánzó tesztobjektumot.
Négy sikeres tesztre és nulla hibára számíts. Ha a `npm ci` nem fut le, ellenőrizd a Node
verzióját és a csomagnyilvántartóhoz való kapcsolatot. Ha a tesztcsomag nem találja a TypeScript-buildet, ismételd meg a telepítési és buildelési lépéseket, mielőtt futtatod a
TypeScript-buildet `npm test`.

## Ellenőrzés és folytatás

Először kövesd az [Inspector CLI beállítási útmutatóját](../../README.md#inspector-cli-setup) .
Ebből a könyvtárból:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Az alkalmi Inspector-parancsok egyébként alapértelmezés szerint a régi protokollkorszakot használják.
Ebben a példában nincs távoli figyelő vagy OAuth-megvalósítás. Az OAuth egy
keretrendszer, amely szolgáltatásokhoz biztosít hozzáférést; itt a bizalmi határ az a helyi folyamat, amely
elindítja a szervert.

## Ellenőrzés és folytatás

Keresd meg a `completion` regisztrációját az [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js)fájlban. Mit
ad vissza modellkapcsolat nélkül?

A szerver ellenőrzi az eszközök bemeneteit, és erőforrássablont biztosít; mind a
kiegészítési, mind a keresési válasza szimulált. Térj vissza a
[lecke feladatához](../../README.md#exercise) vagy próbáld ki a
[lapozást](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->