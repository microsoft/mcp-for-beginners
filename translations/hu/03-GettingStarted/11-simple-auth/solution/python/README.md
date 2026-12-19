# Hatókörhöz kötött OAuth-hozzáférési tokenek ellenőrzése

Ez a lecke a következőt célozza: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtasson helyi MCP-kiszolgálót, amely megbízható kibocsátótól származó, hatókörhöz kötött tokeneket fogad el.

## Mit fog megtanulni

Ellenőrizze a token aláírását és claimjeit, és követeljen meg egy adott hatókört.

## Előfeltételek

Használja a CPythont **3.13.17**, **mcp==2.3.0**, és **PyJWT==2.15.1**.
Megbízható kibocsátóra van szüksége, amely hozzáférési tokent tud kibocsátani ehhez a helyi erőforráshoz.
A JWT, az RS256 és a JWKS terminológiájáról lásd a
[JWT-labort](../../code/jwt-lab/python/README.md).

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS vagy Linux rendszeren használja a `source .venv/bin/activate` és
`[ -e .env ] || cp .env.example .env`. A másolási lépés megőrzi a már meglévő
`.env` fájlt.
Állítsa be a `OAUTH_ISSUER`, `OAUTH_JWKS_URL`értéket, és a `MCP_RESOURCE` értékét a megbízható
engedélyezési kiszolgálóhoz és a helyi végponthoz. Az erőforrásnak
`http://127.0.0.1:8000/mcp` értékűnek kell lennie ehhez az indítási parancshoz.
Szerezzen be hozzáférési tokent az adott erőforráshoz tartozó/közönséggel és a pontos hatókörrel
`Admin.Write`; állítsa be a `MCP_ACCESS_TOKEN`értéket. Az ellenőrző megköveteli a `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`értéket, valamint egy szóközzel elválasztott `scope` karakterláncot.
A kibocsátó konfigurációja legyen összhangban a token pontos kibocsátói URL-jével.
Helyi fejlesztésen kívül használjon HTTPS-t a kibocsátóhoz és a JWKS-hez.

```powershell
python server.py
```

Egy másik terminálban, ugyanazzal a környezettel futtassa a következőt: `python client.py`.
Az eredmény az aktuális időt tartalmazza, `+00:00` UTC-eltolással.
Soha ne véglegesítse a következőt: `.env`. `util.py` tokeneket ellenőriz; többé nem generál
tokeneket, és nem ír hitelesítő adatokat ide: `.env`.

## Mit tanul meg és mit ellenőriz

A kiszolgáló a konfigurált JWKS URL-en keresztül ellenőrzi az RS256-aláírásokat,
a kibocsátót, a közönséget, a lejáratot, az identitásra vonatkozó claim-eket és a pontos hatókör-tagságot.
Az SDK `AuthSettings(validate_token_resource=True)` erőforrás-hozzárendelést ad hozzá.
Az SDK RFC 9728 szerinti védett erőforrás-metaadatokat és 401-es kihívásokat biztosít;
az RFC 8707 az ehhez az erőforráshoz köti a kibocsátott tokeneket.
A kiszolgáló nem továbbítja a hozzáférési tokeneket másik szolgáltatásnak.

Az [alapszakasz](../../code/basic/python/README.md) ugyanezt az ellenőrzőt használja, de
megköveteli a `mcp:read`értéket; ez a szakasz egy másik engedélyezési szabályzatot mutat be.
A [JWT-labor](../../code/jwt-lab/python/README.md) az aláírásokat magyarázza, nem pedig az
OAuth-tokenek kibocsátását. Egyik szakasz sem helyettesít valódi engedélyezési kiszolgálót.

Futtassa a [közös Python-teszteket](../../../tests/python/README.md) a
tároló gyökeréből. A tesztek valódi HTTP-figyelőt és csak tesztelésre szolgáló JWKS-kibocsátót, hibás bearer fejléceket, érvénytelen aláírásokat, kibocsátó-
közönség-,/lejárati/hibákat, pontos hatókör-ellenőrzéseket, metaadatokat, UTC-időbélyegeket, valamint Host-
és Origin-ellenőrzéseket tesztelnek./Ezek az offline tesztek nem igazolják a külső kibocsátóval való integrációt vagy az interaktív
bejelentkezést;
a PKCE-hez/külön konfigurált engedélyezési kiszolgáló szükséges.

Forrásminta: [a hivatalos SDK engedélyezési megoldása](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Ellenőrizze, mit tanult

Kibocsát tokeneket ez a kiszolgáló? Nem. Egy konfigurált engedélyezési
kiszolgálótól származó hozzáférési tokeneket ellenőriz.

## Hibaelhárítás

Ha az ügyfél nem tud csatlakozni, ellenőrizze, hogy a kiszolgáló a 8000-es porton fut-e.
401-es vagy 403-as válasz esetén ellenőrizze a token kibocsátóját, közönségét és lejáratát, valamint azt, hogy a
`Admin.Write` hatókör egyezik-e a beállításokkal. Ne ossza meg a tokent, és az azt tartalmazó naplókat
sem.

## Összefoglalás

A kiszolgáló ellenőrzi a kibocsátótól kapott tokeneket, és érvényesíti a megkövetelt hatókört.

## Mi következik

Folytassa az [OAuth-résszel.](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->