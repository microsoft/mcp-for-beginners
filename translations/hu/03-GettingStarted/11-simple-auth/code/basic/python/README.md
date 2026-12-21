# MCP-végpont védelme

Ez a lecke az alábbiakra vonatkozik: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Csatlakoztass egy helyi MCP-klienst egy kibocsátó által biztosított tokennel védett szerverhez.

## Amit megtanulsz

Állítsd be a tokenek ellenőrzését, és különböztesd meg a hitelesítést a tokenek kibocsátásától.

## Előfeltételek

Használj CPython-t **3.13.17**, **mcp==2.3.0**, és **PyJWT==2.15.1**.
Szükséged lesz egy megbízható kibocsátóra, amely hozzáférési tokent tud kiadni ehhez a helyi erőforráshoz.
Az RS256 és a JWKS JWT-vel kapcsolatos fogalmairól lásd a [JWT-gyakorlatot](../../jwt-lab/python/README.md).

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS vagy Linux rendszeren használd a következőt: `source .venv/bin/activate` és
`[ -e .env ] || cp .env.example .env`. A másolási lépés megőrzi a már meglévő
`.env` fájlt.
Állítsd be a `OAUTH_ISSUER` és `OAUTH_JWKS_URL` értékét a megbízható kibocsátódra és annak nyilvános kulcsokat tartalmazó
készletének URL-jére, majd állítsd be a
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Szerezz be egy RS256 hozzáférési tokent ettől a kibocsátótól, amelynek audience értéke/resource pedig pontosan
legyen `MCP_RESOURCE` a pontos scope pedig `mcp:read`. Tedd a következőbe: `MCP_ACCESS_TOKEN`.
Helyi fejlesztésen kívül használj HTTPS-t a kibocsátóhoz és a JWKS-hez.

```powershell
python server.py
```

Futtasd a következőt: `python client.py` egy második terminálban, ugyanazt a környezetet használva.
A kliens felderíti a modern szervert, és meghívja a következőt: `get_time`, amely
időzónával rendelkező UTC-időbélyeget ad vissza. Soha ne véglegesítsd a következőt: `.env` vagy ne használj szolgáltatói API-kulcsot
MCP-hozzáférési tokenként.

## Amit megtanulsz

A hivatalos SDK `TokenVerifier` és `AuthSettings` gondoskodik a hitelesítésről,
a pontos hatókörökről és az erőforrás kötéséről. Ez a szakasz a közös
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)elemet használja, amely az RS256-aláírásokat a JWKS, a kibocsátó, a közönség, a kötelező identitásállítások és a
lejárat alapján ellenőrzi. A megoldás szakaszban a következő szükséges:
az `Admin.Write` helyett `mcp:read`.
Nincs többé rögzített token vagy egyedi fejléc-elemző middleware.

Az SDK közzéteszi a következőt: `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
A hitelesítetlen hívások 401-es választ kapnak a következővel: `WWW-Authenticate` és egy metaadatokra mutató
hivatkozással. A megfelelő hatókörrel nem rendelkező érvényes tokenek 403-as választ kapnak.
A pontos erőforráshoz tartozó token kérése az RFC 8707-et követi.
Ez a példa egy meglévő tokent használ; nem mutat be interaktív
bejelentkezést, hozzájárulást vagy PKCE-t.

Futtasd a [közös Python-teszteket](../../../../tests/python/README.md) a
adattár gyökeréből. A tesztek egy helyi, kizárólag tesztelésre szolgáló JWKS-kibocsátót használnak valódi RSA-aláírásokkal, nem pedig megkerülő ellenőrzőt. Külső kibocsátóval való integrációhoz
hitelesítő adatokra és megbízható kibocsátóra van szükség.
Forrásminta:

hivatalos SDK-engedélyezés [Ellenőrizd, hogy érted-e](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Ez a példa bocsát ki hozzáférési tokeneket? Nem. Egy megbízható kibocsátótól származó tokeneket ellenőriz.

kibocsátó.
Hibaelhárítás

## Ha a kliens nem tud csatlakozni, ellenőrizd, hogy a szerver fut-e a 8000-es porton.

401-es vagy 403-as válasz esetén ellenőrizd, hogy a token kibocsátója, közönsége, lejárata és
hatókör-beállításai egyeznek-e. Ne oszd meg a tokent vagy az azt tartalmazó naplókat. `mcp:read`
Összefoglalás

## A szerver a kérés kiszolgálása előtt ellenőrzi a kibocsátó által biztosított tokent.

Mi következik?

## Folytasd a következővel:

hitelesítési megoldás [.](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->