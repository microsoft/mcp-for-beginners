# Példa: Alap Host

Ez a lecke a következő specifikációt veszi alapul: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Egy helyi referenciahoszt, amely aktuális MCP-szerverekhez csatlakozik, és megjeleníti
az eszközök felhasználói felületeit külön originű iframe-sandboxon keresztül. Nem jelent éles környezetben
biztonsági határt tetszőleges, nem megbízható alkalmazások számára.

Ez az alap host alkalmazás helyi fejlesztés alatt MCP alkalmazások tesztelésére is használható.

## Mit fogsz megtanulni

Csatlakoztasd a gazdagépet egy helyi alkalmazáskiszolgálóhoz, és vizsgáld meg, hogyan jelenít meg egy eszközfelületet.

## Előfeltételek

Használja a Node.js 26.14.0 LTS-t és egy böngészőt. Induljon ki a teljes adattár klónjából, és
tekintse át [az MCP Apps leckét](../../../README.md).

## Kulcsfontosságú fájlok

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React-gazda
  az eszközválasztáshoz, a paraméterekhez és az iframe-ek kezeléséhez.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Külső
  iframe-proxy érvényesítéssel és kétirányú üzenettovábbítással.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Kiszolgálókapcsolat,
  eszközhívás és AppBridge-beállítás.

## Kezdés

Futtasd `npm test` a témaregressziós ellenőrzéshez Vitest 4-gyel, és
`npm run build` a típusellenőrzéshez és mindkét hostoldal összeállításához.
Először buildeld le és indítsd el az [alkalmazáskiszolgálót](../../../code/typescript/README.md).
Ezután ebből a könyvtárból indítsd el a hostot:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Alapértelmezés szerint a gazdagép a(z) `http://127.0.0.1:3001/mcp` rögzített
`2026-07-28` felderítést használva csatlakozik, SSE vagy régi tartalékmegoldás nélkül. Mindkét gazdagépport
8080-nak és 8081-nek szabadnak kell lennie. A kiszolgálók csak a(z) `127.0.0.1` és elutasítják a
nem engedélyezőlistán szereplő Host- és Origin-értékeket. Különböző MCP-végpontokat egy JSON
tömböt a(z) `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

A böngészőben válaszd ki a kiszolgálót és `get-time` eszközt, majd válaszd ki **Hívd
meg az eszközt**. Vizsgáld meg a visszaadott időbélyeget és a megjelenített felületet; az időbélyeg
változik.

## Architektúra

Ez a példa dupla iframe-es sandboxmintát használ a felhasználói felület elkülönítésére:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Miért két iframe?**

- A külső iframe külön eredeten fut (8081-es port), így megakadályozza a közvetlen
  hozzáférést a gazdagéphez.
- A belső iframe HTML-t kap a `srcdoc` segítségével, és a sandbox
  attribútumai korlátozzák.
- Az üzenetek a külső iframe-en keresztül áramlanak, amely ellenőrzi és továbbítja őket.

Az eredetek elkülönítése és a sandbox-korlátozások csökkentik a gazdagép DOM-jához való hozzáférést.
Ellenőrizze az üzenetek validálását, a CSP-t, az engedélyezett erőforrás-tartományokat, az engedélyezést,
és a telepítési konfigurációt, mielőtt megbízna a külső alkalmazás tartalmában.

## Hibaelhárítás

Ha a gazdagép nem tud csatlakozni, ellenőrizze, hogy az alkalmazáskiszolgáló a következő címen fut-e
`http://127.0.0.1:3001/mcp` és hogy a 8080-as és 8081-es portok szabadok.
Ha a felület nem jelenik meg, vizsgálja meg az eszköz eredményét, és építse újra az alkalmazás
kiszolgálójának felhasználói felületét.

## Ellenőrizd, hogy megértetted-e

Az iframe-korlátozások helyettesítik az alkalmazás biztonsági vezérlőinek felülvizsgálatát? Nem.
Ellenőrizd az üzenetek érvényesítését, az engedélyeket és a telepítési beállításokat is.

## Összefoglaló

A gazdagép csatlakozik egy MCP-kiszolgálóhoz, és megjeleníti a hozzá kapcsolt alkalmazáserőforrást.

## Mi következik

Vissza az [MCP Apps leckéhez](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->