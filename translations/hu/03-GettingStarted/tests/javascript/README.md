# JavaScript- és TypeScript-protokoll-ellenőrzések

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Amit megtanulsz

Ezt az opcionális, középhaladó referenciát használd a
[Tesztelés és hibakeresés](../../08-testing/README.md).
45–90 perces becslésének része, a beállítási idő nélkül.
Lefuttatod a mintateszteket, majd ellenőrzöd, hogy a szerverek megfelelően válaszolnak-e
egy valódi MCP-kliensnek.

## Előfeltételek

Végezd el a [Első TypeScript-szerver](../../01-first-server/solution/typescript/README.md).
Az eszközök, erőforrások és promptok felfrissítéséhez lásd az alábbiakat:
[Alapfogalmak](../../../01-CoreConcepts/README.md).
Használd a Node.js 26.14.0 LTS-t és az npm-et. Az alábbi parancsok Bash-t használnak (Git Bash használatával
Windows) a repository gyökérkönyvtárából. Olvasd el a [02. modult](../../../02-Security/README.md)
mielőtt az autentikációs mintákkal dolgoznál. A tesztekhez nincs szükség valódi hitelesítő adatokra.

## Hogyan működnek az ellenőrzések

Minden mintának saját függőségei vannak. A megosztott futtató a 2.4.0 SDK-t importálja
az first-server mintából, nem pedig egy másik példány telepítésével. A Node
adapter 2.1.2-es; az MCP Apps kiterjesztést használó minták a 2.0.4-es verziót rögzítik.

## 1. lépés: Telepítés és buildelés

Telepítsd az egyes lockfile-okban pontosan megadott csomagokat buildelés előtt. A szülő
[MCP Apps](../../15-mcp-apps/README.md) indítóprogramja is buildeli `my-app` ezért mindkettőnek
előbb telepítenie kell a csomagjait. Futtasd ezt a blokkot Bashben:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## 2. lépés: Az egyes minták tesztelése

Futtasd a minták saját tesztjeit a repository gyökérkönyvtárából:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## 3. lépés: A szerverek együttes tesztelése

Futtasd le egyszer a megosztott protokollteszt-csomagot a repository gyökérkönyvtárából:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Keress nulla hibát a Node végső tesztösszesítésében. Ha a futtató azt jelzi,
hogy hiányzik egy SDK-csomag vagy `build/index.js`, ellenőrizd, melyik mintát nevezi meg a hiba. A 3. lépés újbóli futtatása előtt fejezd be az 1. lépés mindkét ciklusát.
nevezi meg. A 3. lépés újbóli futtatása előtt fejezd be az 1. lépés mindkét ciklusát.

A futtató kilenc olyan szervert indít, amelyek szabványos bemenetet és kimenetet használnak (stdio),
három HTTP-célt és egy MCP Apps tesztgazdagépet. Kliensei a
`2026-07-28` verziót használják, régebbi verzióra való visszaállás nélkül. Felderítik a
képességeket, felsorolják és meghívják az eszközöket, valamint olvassák az erőforrásokat, sablonokat és promptokat
ahol elérhetők. Más ellenőrzések közvetlenül vizsgálják az üzeneteket: például
nem támogatott verzió esetén ezt adja vissza: `-32022` hiányzó erőforrás esetén pedig ezt adja vissza: `-32602`.

Ugyanez a tesztcsomag transzpilálja és végrehajtja a tényleges önálló
`02-client/client_example_typescript.ts`valamint lefuttatja a lefordított alap
klienst.

A HTTP-ellenőrzések kiterjednek az útválasztási fejlécekre, a helyi Host- és Origin-ellenőrzésekre,
az autentikációs hibákra és a tokenellenőrzésekre, amelyek a
[Egyszerű autentikáció](../../11-simple-auth/README.md):
hatókörét, felhasználóját, kibocsátóját, közönségét és lejáratát vizsgálják. Azt is ellenőrzik, hogy nincs
protokoll-munkamenetfejléc, és megerősítik, hogy nincs önálló
GET-adatfolyam.
A JWT-gyakorlat kifejezetten megadott fájlneveket használ, nem kapcsolatállapotot.
Az önálló JWT-labor egy tokenaláírási gyakorlat, nem MCP-szerver.

A modellkliens-tesztek a szolgáltatót szimulálják, miközben a valódi MCP
szerver fut. Nincs szükség felhőbeli hitelesítő adatokra, telepítésre vagy fizetős szolgáltatásokra.
A böngészőben történő megjelenítés, az élő szolgáltatói hívások, a külső szerkesztőintegrációk és a
konténeres/felhőbe telepítés külön ellenőrzést igényel.

## Inspector

Használd az Inspector 2.18.0-t a `--protocol-era modern`verzióval. Ha egy registry 404-et ad
ehhez a verzióhoz, buildeld le a
[hivatalos kiadást](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
a régebbi csomag behelyettesítése helyett. Az SDK-tesztek nem Inspector-futtatások.

Az Inspector leegyszerűsíti a megjelenített kimenetet. A megosztott tesztek az eredeti protokollüzenetek
mezőit is ellenőrzik.

## Ellenőrizd, hogy érted-e

A sikeres modellkliens-teszt azt jelenti, hogy az éles szolgáltatód konfigurálva van?
Nem. A modell válasza szimulált; a kliens továbbra is egy valódi helyi
MCP-szervert hív.

## Összefoglalás és következő lépés

A célzott tesztek az egyes mintákat ellenőrzik. A megosztott tesztcsomag azokat az
üzeneteket ellenőrzi, amelyeket a kliensek és szerverek egymással váltanak. Térj vissza a
[Tesztelés és hibakeresés](../../08-testing/README.md) részhez, hogy megtervezd a saját tesztedet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->