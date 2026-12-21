# TypeScript: gyakorlati szerverkészítés

Ez a lecke a következőkre épül: [MCP specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használd a Node.js-t `26.14.0`, `@modelcontextprotocol/server` `2.4.0`-t és a Zodot
`4.6.7`. Ez egy lehetőség a
[gyakorlati megvalósítási leckében](../../README.md), amely a beállítás és a letöltések nélkül 60–120
percet vesz igénybe. Ismerd a TypeScript alapjait és az MCP-eszközöket.
Elkészíted és futtatod a szervert, kipróbálod a típusos eszközét és erőforrását, valamint
megállapítod, mely válaszok szimuláltak.
Az SDK a szerver készítéséhez használt könyvtár. Az erőforrássablon változó részt tartalmazó
címeket határoz meg, az érvényesítés pedig ellenőrzi az eszközargumentumok típusait.
A monitorozási események olyan üzenetek, amelyeket a program annak rögzítésére küld, hogy mi történt.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) a típusos eszközregisztrációt és az érvényesítést mutatja be,
valamint a monitorozási eseményeket és az `test://{query}` erőforrássablont. A `demo-model`
kiegészítési és keresési eredmények szimuláltak; nincs szükség szolgáltatói hitelesítő adatokra.
A kiegészítési lehetőségek nem jelentenek valódi adatfolyam-alapú vagy modellalapú
generálási megvalósítást.

## Telepítés, buildelés és futtatás

Ebből a könyvtárból:

```powershell
npm ci
npm run build
npm start
```

A szerver kliensre vár a szabványos be-/kimeneten (stdio). A
`serveStdio` használatával indítja el az aktuális protokollt, és elutasítja a régebbi kapcsolódási
kísérleteket. A naplók a szabványos hibakimenetre (stderr)kerülnek, nem a szabványos kimenetre (stdout),
amely a protokollüzeneteket továbbítja.
A leállításhoz nyomd meg a Ctrl+C billentyűkombinációt. Az Inspector nélküli kipróbáláshoz állítsd le, majd futtasd
az alábbi közös teszteket; ezek saját szervert indítanak.

## Mindkét Node.js-megvalósítás tesztelése

A közös tesztcsomag itt található:
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Telepítsd a kliensfüggőségét is:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

A képességfelderítés segítségével a kliens megismerheti a szerver által támogatott funkciókat. A négy ellenőrzés elindítja
mindkét szervert, és lefedi a képességek felderítését, az eszköz- és erőforrásműveleteket, az érvénytelen modelleket
és a nem támogatott verziókat. Emellett megvizsgálják az
eredmények és a gyorsítótár metaadatait: a gyorsítótár metaadatai leírják, hogy egy eredmény
tárolható-e és felhasználható-e újra.
Négy sikeres tesztre és nulla hibára számíts. Ha hiányzik egy függőség, ellenőrizd, hogy
a parancs `npm ci` mindkét könyvtárban sikeresen lefutott-e. Ha hiányzik a build, futtasd újra
`npm run build` ebben a könyvtárban.

## A lefordított szerver vizsgálata

Először kövesd az [Inspector CLI beállítási útmutatóját](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

A mintában nincs HTTP-figyelő vagy OAuth-megvalósítás. Az OAuth egy olyan
keretrendszer, amely a szolgáltatásokhoz való hozzáférés engedélyezésére szolgál. Ne tedd közzé ezt az alfolyamat-alapú
átvitelt hitelesítés nélküli távoli szolgáltatásként.

## Ellenőrzés és folytatás

Keresd meg a típusos `completion` regisztrációt a [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Mit ad vissza modell megkeresése nélkül?

A szerver típusos eszközregisztrációt használ, és ellenőrzi a bemeneteket. A kiegészítési
és erőforráseredményei szimuláltak; a rendszer nem fordul szolgáltatóhoz. Térj vissza a
[lecke feladatához](../../README.md#exercise) vagy próbáld ki a
[lapozást](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->