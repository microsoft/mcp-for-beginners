# Az MCP App-példa futtatása

Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtasson egy interaktív alkalmazásfelületeket biztosító helyi MCP-kiszolgálót egy kompatibilis
gazdagépen.

## Amit megtanul

Indítsa el a kiszolgálót, csatlakoztasson egy gazdagépet, és vizsgálja meg egy eszköz eredményét és felületét.

## Előfeltételek

Végezze el az [MCP Apps leckét](../../README.md), használja a Node.js 26.14.0 LTS-verzióját, és
induljon egy teljes repository-klónból. Szüksége lesz Copilottal ellátott VS Code-ra vagy a
mellékelt alapszintű gazdagépre és egy böngészőre.

## Telepítés

1. Lépjen a *my-app* mappába
1. Futtassa a `npm ci` parancsot a rögzített frontend- és backend-függőségek telepítéséhez.

A kiszolgáló indítása előtt készítse el a backend deklarációit és a frontend felületét:

```sh
npm run build
```

A build típusellenőrzi a backendet, és a felület csomagját ide írja: `dist/mcp-app.html`.
A generált kimenet nincs verziókezelésbe felvéve. Futtassa a `npm test` parancsot az újbóli buildeléshez, majd próbálja ki a
kiszolgálót felületet kezelni képes gazdagép nélkül.

## A backend futtatása

`npm start` két folyamatot indít el: a Vite módosítás esetén újraépíti az alkalmazás felületét, (`mcp-app.html`)
a `tsx` pedig futtatja a kiszolgálót (`main.ts`). A parancsfájl
Windows rendszeren is működik.

Ennek az alkalmazásnak két része van: a backend és a gazdagép.

Indítsa el a backendet a következő paranccsal:

```sh
npm start
```

Ez a backendet a következő címen indítja el: `http://127.0.0.1:3001/mcp`. Elérhetővé teszi a `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`végpontokat, valamint az alkalmazás
nevű eszközét `ping` (nem pedig az eltávolított protokoll-ping metódust). A `ping`
kivételével mindegyik egy felületi erőforrásra hivatkozik (`ui://...`) , amelyet a gazdagép jelenít meg.

A példa csak loopback kapcsolaton érhető el, és a következő böngészőeredeteket engedélyezi: `http://127.0.0.1:8080`
és `http://localhost:8080`. Ne tegye nyilvánossá a továbbított portot. Távoli
telepítéshez kifejezetten meg kell adni a megbízható Host- és/Origin-beállításokat, a HTTPS-t és a
hitelesítést; a telepítés nem része ennek a helyi gyakorlatnak.

## 1. lehetőség: Az alkalmazás tesztelése Visual Studio Code-ban

A backend futása közben válassza ki a **Copilotot** a VS Code-munkamenet céljaként.
Futtassa a **MCP: Add Server**, parancsot, válassza a **HTTP**, lehetőséget, majd adja meg a
`http://127.0.0.1:3001/mcp`címet. Adjon nevet a kiszolgálónak, válassza a **Global** >
**Copilot Global**, lehetőséget, majd tekintse át a bizalmi figyelmeztetéseket.

Kérje meg a Copilotot, hogy használja a kiszolgáló `get-faq` eszközét, és vizsgálja meg az eszköz eredményét.
Az MCP Apps-kompatibilis gazdagép meg tudja jeleníteni a hozzá tartozó felületet, például ezt a
korábbi VS Code-példát:

![GYIK-felület, amely egy garanciával kapcsolatos választ és egy lekérdezési mezőt jelenít meg.](../../../../../../translated_images/hu/vscode-ui.f2771dcfce25ca0f.webp)

## 2. lehetőség: Az alkalmazás tesztelése gazdagéppel

Ez a lecke tartalmazza az alapszintű gazdagép másolatát innen:
<https://github.com/modelcontextprotocol/ext-apps> a következő helyen:
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Önállóan telepíthető és buildelhető, így nem kell klónoznia a forrás
repositoryt. Abban a repositoryban további gazdagépeket is talál, ha másokat is ki szeretne próbálni.

Hagyja futni az előző lépésben elindított backendet, majd egy külön terminálban:

1. Lépjen a következő mappába: *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Telepítse a függőségeket:

    ```sh
    npm ci
    ```

1. Készítse el és indítsa el a gazdagépet:

    ```sh
    npm start
    ```

    Ez a következő címen teszi elérhetővé a gazdagépet: `http://localhost:8080` (a sandboxát pedig a következő porton:
    8081). Nyissa meg a böngészőben; a backendhez itt csatlakozik:
    `http://127.0.0.1:3001/mcp`. A gazdagép megjelenít egy kiszolgáló- és eszközválasztót:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/hu/mcp-app.50dd20a779bea32f.webp)

A mellékelt gazdagép rögzíti a `2026-07-28` beállítást, és nem próbálkozik újra a régi SSE
átvitellel. Használja a Node.js 26.14.0 LTS-verzióját és az MCP Apps-protokoll ezen
verzióját támogató gazdagépet.

## Próbálja ki az alkalmazást

Próbálja ki az alkalmazást a következő módon:

- Válassza ki a **Call Tool** gombot a `get-time` kiválasztásával. A visszaadott
  időbélyeg változó értékű:

    ![Eszközeredmény, amely időbélyeget és a felület betöltési jelzőjét jeleníti meg.](../../../../../../translated_images/hu/tool-result.cfec4814ce8e0146.webp)

Továbblépés előtt ellenőrizze az eszköz eredményét és a megjelenített felületet.

## Hibaelhárítás

Ha a gazdagép nem tud csatlakozni, ellenőrizze, hogy a backend továbbra is fut-e itt:
`http://127.0.0.1:3001/mcp`. Ha a felület nem jelenik meg, ellenőrizze, hogy
a gazdagép támogatja-e az MCP Apps alkalmazásokat, és vizsgálja meg az eszköz eredményét.

## Ellenőrizze, mit tanult

Biztosít az alkalmazáspélda helyi változata éles környezetben használható hitelesítést? Nem. A
loopback címhez kötődik, és távoli telepítés előtt további védelmi intézkedéseket igényel.

## Összefoglalás

Az MCP Apps-gazdagép meg tudja jeleníteni az eszközhöz társított felületi erőforrást.

## Mi következik?

Tekintse át a [basic host](../../ext-apps/examples/basic-host/README.md) működését, hogy megtudja,
hogyan jeleníti meg az alkalmazásfelületeket.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->