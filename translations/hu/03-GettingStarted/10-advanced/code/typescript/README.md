# Alacsony szintű eszközkezelők

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtass egy helyi szervert típusos eszközregiszterrel és alacsony szintű kéréskezelőkkel.

## Amit megtanulsz

Eszközök felsorolása és argumentumaik ellenőrzése a kezelő meghívása előtt.

## Előfeltételek

Használd a Node.js 26.14.0 LTS-t és a moduláris SDK 2.4.0-s verzióját. Ez a példa egy típusos
eszközregisztert tart fenn, és alacsony szintű, karakterlánc-műveleteket végző kezelőket rendel a következőkhöz: `tools/list`
és `tools/call` között `McpServer.server`. A Zod ellenőrzi az argumentumokat a
visszahívások futtatása előtt; az SDK biztosítja a korszerű kérés- és válaszburkot.
Először tekintsd át a [haladó szerverekről szóló leckét](../../README.md) .

## Telepítés, buildelés és futtatás

Ebből a könyvtárból futtasd:

```sh
npm ci
npm run build
npm start
```

A szerver az indítási diagnosztikát a stderrre írja, és a JSON-RPC-re vár a
stdin bemenetén. Ha az stdout üres, az nem jelent hibát. Állítsd le a **Ctrl+C billentyűkombinációval**.

## Tesztelés

```sh
npm test
```

A teszt buildeli a mintát, ellenőrzi a számtani visszahívásokat és a JSON-sémákat,
és mindkét eszközt meghívja a hivatalos SDK-ügyfélen keresztül, amelynek verziója rögzítve van: `2026-07-28`.

Az Inspector 2.18.0-val:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

A lista tartalmazza a következőket: `add` és `subtract`, amelyek mindegyikéhez numerikus `a` és `b`.
A hívás szöveges eredményt ad vissza, amely tartalmazza a visszahívás válaszát. `3`.
Az eszköz eredménye a megadott argumentumokat is tartalmazza; a példa kipróbálásakor
ne használj érzékeny adatokat.

Használd a `--tool-name add2` kódot egy ismeretlen eszköz kipróbálásához, vagy `--tool-arg a=1 c=2`
hagyd ki a kötelező `b`argumentumot. Az Inspector még az elosztás előtt elutasíthatja az ismeretlen neveket;
a közvetlen hívás eljut a szerver `isError: true` eredményéig. Érvénytelen
argumentumok esetén az eszköz hibát ad vissza a Zod diagnosztikai üzenetével, nem pedig sikeres
számtani eredményt.

A [megosztott protokollteszt-csomagban](../../../tests/javascript/README.md) találsz
nyers protokollüzeneteket ellenőrző teszteket, valamint hivatalos forrásból származó Inspector-alternatívát arra az esetre, ha a regiszter
nem tartalmazza a rögzített verziójú kiadást.

## Hibaelhárítás

Ha egy parancs nem talál egy buildelt fájlt vagy csomagot, futtasd a következőt: `npm ci` majd ezt:
`npm run build` ebben a könyvtárban, mielőtt újra próbálkoznál.

## Ellenőrizd, mit értettél meg

Mi történik, ha a hívó kihagy egy kötelező argumentumot? Az ellenőrző
eszközhibát jelez számtani eredmény visszaadása helyett.

## Összefoglalás

A regiszter leírja az eszközöket, és ellenőrzi az argumentumaikat az elosztás előtt.

## Mi következik?

Térj vissza a [haladó szerverekről szóló leckéhez](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->