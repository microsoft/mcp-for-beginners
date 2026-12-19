# Helyi JWT-engedélyezés

Ez a lecke a következőkre vonatkozik: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtasson egy helyi szervert, amely ellenőrzi az aláírt oktatási tokent és annak hatókörét.

## Amit megtanul

Hozzon létre egy tokent, hívjon meg egy védett eszközt, és vizsgáljon meg egy elutasított hatókört.

## Előfeltételek

Használja a Node.js 26.14.0 LTS-verzióját. Ez a helyi HS256-gyakorlat a tokenek érvényesítését és a
hatókör-ellenőrzést tanítja, nem az éles OAuth használatát. Ne tegye nyilvánosan elérhetővé, és ne használja újra az
oktatási tokeneket.
Először tekintse át a [hitelesítési leckét](../../README.md) .

## Beállítás és futtatás

Telepítse a függőségeket, és készítse el a buildet ebből a könyvtárból:

```sh
npm ci
npm run build
```

Hozzon létre egy aláíró titkot a PowerShellben, majd egy rövid élettartamú tokent:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

A generátor a tokent a figyelmen kívül hagyott `.env.token` fájlban tárolja anélkül, hogy
kiírná vagy módosítaná a `.env`fájlt. Egy újabb token létrehozása felülírja `.env.token`.
Ne ossza meg a tokent, és ne véglegesítse a fájlt. Az operációs rendszer engedélyeivel korlátozza a fájlhoz való hozzáférést.
A token egy óra múlva lejár.
POSIX-rendszereken a generátor írás előtt csak a tulajdonos számára engedélyezett jogosultságokat állít be, akkor is, ha egy meglévő fájlt cserél le.
Windows rendszeren saját maga állítsa be a fájl ACL-jét; a POSIX-mód bitek nem nyújtanak védelmet a Windows ACL-ek számára.
saját maga; a POSIX-mód bitek nem nyújtanak védelmet a Windows ACL-ek számára.
Egy másik terminálban, ebből a könyvtárból futtassa a `npm run client`parancsot. A kliens beolvassa
ezt a tokent, és rögzíti a `2026-07-28`;
szerver minden kérésnél ellenőrzi a HS256-ot, a lejáratot, a kibocsátót, a célközönséget, a felhasználót és a `User.Read` hatókört
értéket is. A szerver újraindításakor ugyanazt a `JWT_SECRET` értéket állítsa be.

A szerver a következő címhez kötődik: `127.0.0.1:8000/mcp`, elutasítja a nem megbízható Host/és Origin értékeket,
és nem tart fenn munkamenet-szállításokat. `process-files` a fájllistáját
kifejezetten kapja meg, ahelyett hogy rejtett, munkamenetenkénti állapotot tárolna. A kliens
jelzi `Files processed: 3`: a példa a megadott neveket számolja meg; nem
olvassa be ezeket a fájlokat. A `src/server.ts`kötelező hatókör módosításához erről `User.Read`
erre `User.Write`állítsa át, készítse el újra a buildet, majd indítsa újra a megfigyeléséhez, hogy megjelenik-e az `403`. A befejezés után állítsa vissza az eredeti
hatókört, és készítse el újra a buildet.

## Alapfogalmak

A JSON Web Token (JWT) olyan állításokat tartalmaz, mint például a kibocsátója és a célközönsége.
A HS256 közös titokkal írja alá a tokent; a hatókör egy engedélyt azonosít.
Ez a helyi gyakorlat nem OAuth-engedélyezési szerver.

## Hibaelhárítás

Ha a kliens vagy a tokenellenőrző szkript a következőt jelzi: `Run npm run generate first`,
futtassa a `npm run generate` parancsot ebből a könyvtárból a létrehozásához: `.env.token`, majd próbálkozzon újra.

Ha a kliens a következőt kapja: `401`, hozzon létre egy új tokent ugyanazzal a `JWT_SECRET`
értékkel, amelyet a futó szerver használ. Ha a kapcsolatot elutasítják, ellenőrizze, hogy fut-e a szerver.
Ha a kapcsolatot elutasítják, ellenőrizze, hogy fut-e a szerver.

## Regressziós tesztek futtatása

Futtassa a `npm test` parancsot ebből a könyvtárból a tokenlétrehozási és tokenfájl-
regressziós tesztekhez. A közös JavaScript-érvényesítő tesztcsomag is lefuttatja ezeket a teszteket.
A POSIX-jogosultságokat ellenőrző teszt Windows rendszeren kimarad, és nem ellenőrzi a Windows ACL-eket.

## Ellenőrizze, hogy megértette-e

Önmagában egy érvényes aláírás hozzáférést biztosít? Nem. Ez a szerver a token állításait és a kötelező
hatókört is ellenőrzi.

## Összefoglalás

A szerver ellenőrzi a token aláírását, állításait és kötelező hatókörét.

## Mi következik?

Folytassa itt: [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->