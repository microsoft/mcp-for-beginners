# Ismerkedj meg az aláírt JWT-állításokkal TypeScriptben

Ez a lecke a következőt veszi alapul: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a helyi gyakorlat JSON webtokent ír alá és ellenőriz (JWT) egy rögzített
oktatási titkot használ. Nem indít MCP-kiszolgálót, és nem valósít meg OAuthot. Ne használd
a titkot vagy a létrehozott tokeneket valódi hitelesítéshez.

## Amit megtanulsz

JWT aláírása és az ellenőrzéskor visszakapott állítások megtekintése.

## Előfeltételek

Használd a Node.js 26.14.0 LTS-verzióját, és előbb tekintsd át a
[hitelesítési leckét](../../../README.md) először. Ebből a könyvtárból
telepítsd a rögzített függőségeket:

```sh
npm ci
```

## Kód futtatása

```sh
npm run build
```

```sh
npm start
```

A kimenet egy létrehozott tokent és a dekódolt állításokat tartalmazza. A kiállítási és lejárati
időpontok változhatnak. Ha az ellenőrzés sikertelen, nézd meg a program által kiírt hibát; ne
ossz meg valódi hitelesítő adatokat vagy tokeneket, amikor segítséget kérsz.

## Fogalmak

A JWT állításokat (claim-eket) hordoz, például egy alanyt és egy lejárati időt. Az aláírás segít észlelni
az állítások módosítását; egy token aláírása nem valósít meg OAuth-bejelentkezést.

## Ellenőrizd, hogy érted-e

Használd ennek a labornak a rögzített titkát valódi hitelesítéshez? Nem. Ez
csak oktatási célú érték.

## Összefoglalás

A példa egy oktatási célú tokent ír alá és ellenőriz egy közös titokkal.

## Mi következik?

Ismerkedj meg a [helyi JWT-engedélyezési megoldással](../../../solution/typescript/README.md),
amely létrehozott titkot használ, és ellenőrzi az engedélyezési hatókört.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->