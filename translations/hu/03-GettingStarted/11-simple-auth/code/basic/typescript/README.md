# Helyi bearer-hitelesítés

Ez a lecke a következő specifikációt követi: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtasson egy bearer-hitelesítő adattal védett helyi kiszolgálót.

## Amit megtanul

Küldjön oktatási célú tokent egy kéréssel, és figyelje meg, hogy az érvénytelen tokent a rendszer elutasítja.

## Előfeltételek

Használja a Node.js 26.14.0 LTS-verziót. Ez egy helyi oktatási célú hitelesítő adat, nem OAuth
engedélyezési kiszolgáló vagy éles környezetben használható hitelesítési megoldás. Távoli telepítésekhez
HTTPS és a specifikáció engedélyezési folyamata szükséges.
Először tekintse át a [hitelesítési leckét](../../../README.md) .

## Beállítás és futtatás

Ebből a könyvtárból telepítse a függőségeket, és készítse el a mintát:

```sh
npm ci
npm run build
```

PowerShellben hozzon létre egy véletlenszerű oktatási célú tokent, és indítsa el a kiszolgálót:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Másolja ki bizalmasan a megjelenített tokent; ne véglegesítse a verziókezelőben, és ne ossza meg a terminál kimenetét.
Egy második PowerShell-terminálban, ebből a könyvtárból állítsa be a
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` értékét, majd futtassa
`npm run client`.
A rögzített verziójú ügyfél felderíti a kiszolgálót, és meghívja a következőt: `get-current-time`.
A kimenet felsorolja az eszközt, és tartalmazza az aktuális UTC-időt; az idő változhat.
A kiszolgáló csak a következő címhez kapcsolódik: `127.0.0.1:8000`, ellenőrzi a Host és az Origin értékét, és minden kérésnél ellenőrzi
a bearer-hitelesítő adatot. Nem hoz létre MCP-munkamenetet.

Módosítsa az ügyfél környezeti változójának értékét a következőre: `401 Unauthorized`ellenőrzéséhez. A hiányzó
hitelesítő adatokat, valamint a `Bearer` előtag nélküli hitelesítő adatokat is elutasítja.

## Alapfogalmak

A bearer-hitelesítő adat hozzáférést biztosít mindenkinek, aki bemutatja. Tartsa titokban.
Ez a minta egy helyi tokent hasonlít össze; nem állít ki és nem ellenőriz OAuth-tokeneket.

## Hibaelhárítás

Ha az ügyfél nem tud csatlakozni, ellenőrizze, hogy a kiszolgáló még fut-e, mindkét
terminál ugyanazt a tokent használja-e, és a 8000-es portot nem foglalja-e el egy másik folyamat.

## Ellenőrizze, hogy megértette-e

Az oktatási célú token éles OAuth-megvalósítás? Nem. Ez a példa
helyi bearer-hitelesítő adatot használ, és nem valósít meg engedélyezési kiszolgálót.

## Összefoglalás

Az ügyfél minden kéréshez egy helyi oktatási célú tokent küld a kiszolgálónak.

## Folytatás

Folytassa a következővel: [hitelesítési megoldás](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->