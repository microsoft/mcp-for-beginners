# Ismerd meg az aláírt JWT-állításokat

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Írj alá és ellenőrizz egy helyi, oktatási célú tokent MCP-kiszolgáló indítása nélkül.

## Amit megtanulsz

Ismerd fel a gyakori JWT-állításokat, és magyarázd el, mit ellenőriz az aláírás.

## Előfeltételek

Használd a CPythont **3.13.17** és a **PyJWT-t[crypto]==2.15.1**.
A kapcsolódó MCP-példák a következőt használják: **mcp==2.3.0**; ez az előfeltétel-labor azonban nem
szolgál ki MCP-végpontot.

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

macOS vagy Linux rendszeren aktiváld a következővel: `source .venv/bin/activate`.
A program létrehoz egy ideiglenes RSA-kulcsot, aláír egy ötperces RS256 JWT-t,
majd ellenőrzi az aláírást, a kibocsátót, a célközönséget és a lejáratot, mielőtt kiírná az állításokat.
A kulcs és a token nem kerül lemezre.

A kimenet egy Python-szótár, amely a következőket tartalmazza: `iss` (kibocsátó), `aud` (szánt
célközönség), `sub` (alany), `client_id`, `scope`, `iat` (kiállítási idő)és
`exp` (lejárat)Az időpontok minden futtatáskor változnak.

## Amit megtanulsz

A JSON Web Tokenek (A JWT-k) állításokat hordoznak: például azt, hogy ki bocsátott ki egy tokent, és
kinek szánták. Az RS256 egy aláírási algoritmus, amely privát kulcsot használ az aláíráshoz,
nyilvános kulcsot pedig az ellenőrzéshez. A JWKS olyan közzétett nyilvánoskulcs-készlet, amelyet
az ellenőrző az aláírások ellenőrzésére használhat.

A JWT aláírása az adatok sértetlenségét bizonyítja, nem OAuth-bejelentkezést vagy jogosultságkezelő
kiszolgálót. A példa által létrehozott kulcs csak tanulási célra szolgál; ne használd ezt a labort
védett kiszolgálóhoz használható tokenek létrehozására.
Az [alapszintű MCP-kiszolgáló](../../basic/python/README.md) ehelyett egy
külső kibocsátó JWKS-ére támaszkodik, és erőforráshoz kötött hozzáférési tokent követel meg.

Futtasd a [közös Python-teszteket](../../../../tests/python/README.md) a
laborhoz és a valódi HTTP-ellenőrző hibáinak eseteihez a tároló gyökérkönyvtárából.
Ez a labor nem valósít meg interaktív bejelentkezést és PKCE-t.

Hivatkozás: [A PyJWT használata](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Hibaelhárítás

Ha a Python nem tudja importálni a következőt: `jwt` vagy `cryptography`, aktiváld a virtuális környezetet,
majd futtasd újra a következőt: `python -m pip install -r requirements.txt` ebből a könyvtárból.

## Ellenőrizd, mit tanultál

Megvalósítja a JWT aláírása az OAuth-bejelentkezést? Nem. Az aláírás az adatok sértetlenségét bizonyítja;
a bejelentkezéshez és a jogosultságkezeléshez további mechanizmusok szükségesek.

## Összefoglalás

A JWT-aláírás megvédi az állításokat a észrevétlen módosítástól; nem
valósít meg bejelentkezést.

## Mi következik?

Folytasd az [alapszintű MCP-kiszolgálóval](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->