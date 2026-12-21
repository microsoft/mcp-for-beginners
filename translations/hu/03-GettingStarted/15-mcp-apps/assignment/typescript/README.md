# Kő-papír-olló alkalmazásfeladat

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez egy stdio-alapú kiinduló projekt, nem pedig olyan fájlok gyűjteménye, amelyeket egy másik projektbe kell átmásolni.

## Amit megtanulsz

Egy eszköz eredményének megjelenítésének bővítése egy MCP Appban.

## Előfeltételek

Tekintse át a [MCP Apps leckét](../../README.md) és használja a Node.js 26.14.0 LTS-t
a repository teljes klónjával.

## Fordítás és futtatás

Ebből a könyvtárból:

```sh
cd my-app
npm ci
npm run build
```

A(z) `my-app`, konfigurálj egy modern, MCP Apps-kompatibilis gazdagépet a szerver elindításához
a `node --import tsx main.ts`paranccsal, vagy az Inspectorral indítsd el és hívd meg:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Az eredmény győzelmet, vereséget vagy döntetlent jelez; a szerver véletlenszerűen választ.
A gazdagép vagy az Inspector a szabványos bemeneten és kimeneten keresztül indítja el a szervert
(stdio), ezért ne indíts külön `npm start` ehhez a kapcsolathoz.

## Az alkalmazás bővítése

A `play-rps` eszköz a mellékelt `ui://get-time/mcp-app.html` erőforrásra hivatkozik.
Bővítse az eredmény megjelenítését a `src/mcp-app.ts`, majd építse újra. Használja a
[teljes HTTP-példát](../../code/typescript/README.md) a
mellékelt böngészőhosthoz való csatlakozáshoz, nem pedig asztali stdio-host konfigurálásához.

## Hibaelhárítás

Ha a UI-erőforrás nem tölthető be, építse újra innen `my-app` a HTML előállításához.
Ha az Inspector nem telepíthető az Ön registryjéből, tekintse meg a
[forrásból történő buildelés alternatíváját](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Ellenőrizd, mennyire érted

Tartalmazza ez a stdio kiindulóprojekt a böngészős hostot? Nem. Használd a hivatkozott HTTP
példát és annak hostját böngészős teszteléshez.

## Összefoglaló

A gazdagép egy alkalmazás-erőforrást jelenít meg, amely a `play-rps` eszközhöz kapcsolódik.

## Mi a következő?

Hasonlítsa össze a módosításait a [teljes HTTP-példával](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->