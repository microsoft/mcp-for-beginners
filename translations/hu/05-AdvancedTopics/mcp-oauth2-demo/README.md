# OAuth-védelemmel ellátott MCP-köszöntés

Ez a lecke a következőket veszi alapul: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS használata (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
és az MCP Java SDK 2.2.0. A Spring Boot verzióját a [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**3. szakasz · Középhaladó · Becsült idő: 60–120 perc**, a beállítás nélkül,
letöltések és felhő-erőforrások kiépítése nélkül. Először végezze el a [02. modul biztonsági részét](../../02-Security/README.md)
és a [egyszerű hitelesítést](../../03-GettingStarted/11-simple-auth/README.md).

Az OAuth lehetővé teszi, hogy egy kliens hozzáférési tokent szerezzen egy védett erőforráshoz. Itt az
erőforrás az MCP-végpont, a token célközönsége pedig ezt a
végpontot azonosítja. Ez a példa egy olyan program által használt ügyfél-hitelesítő adatok
típusú engedélyezési folyamatot mutat be, amely a saját nevében jár el; felhasználói bejelentkezést nem szemléltet.
A hozzáférési token egy JSON Web Token (JWT): aláírt állítások összessége, beleértve a
kibocsátóját, a megcélzott közönséget és az engedélyeket. A hatókör a kliens által
kért engedélyt nevezi meg.

A **kibocsátó** az engedélyezési kiszolgáló, amely kiadja a tokent. A
**bearer token** olyan token, amelyet a kliens a neki szánt erőforráshoz való hozzáféréshez mutat be,
ezért tartsa titokban. A védett erőforrás metaadatai tájékoztatják a klienst arról, hogy melyik
erőforrás védett, és hol található az engedélyezési kiszolgálója.

> [!WARNING]
> Ez egy helyi, gépek közötti tanulási példa, nem pedig éles környezetben használható identitásszolgáltató.
> A kliensek és a tokenek memóriában tárolódnak, az aláírókulcsok pedig
> indításkor megváltoznak. Soha ne telepítsen megosztott vagy forráskódban tárolt ügyféltitkot.

## Amit megtanul

- Hozzáférési token kiadása az OAuth ügyfél-hitelesítő adatok engedélyezési folyamatával.
- A védett erőforrás metaadatainak felderítése az RFC 9728 használatával.
- Token kérése az MCP-erőforráshoz az RFC 8707 szerinti `resource` paraméterrel.
- A JWT kibocsátójának, célközönségének és `mcp.access` hatókörének ellenőrzése az MCP-kéréseknél.
- Valódi MCP-eszköz meghívása a hivatalos SDK-val és bearer hitelesítéssel.

Az `hello` MCP-eszköz ezen a címen érhető el: `/mcp`. Nincs munkamenet vagy indítási
kézfogás. Az SDK minden kéréshez megadja a metaadatokat és a HTTP-fejléceket.

## Beállítás

Nyissa meg a PowerShellt ebben a könyvtárban: `05-AdvancedTopics\mcp-oauth2-demo`. Állítsa be a
`OAUTH_CLIENT_SECRET` értékét egy egyedi helyi értékre, és ne tegye bele a forráskódba
vagy a shell előzményeibe. Adja meg az értéket a parancssori kérdésnél:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` kilistázza a beállításokat;
a Spring Boot nem tölti be automatikusan a `.env` fájlokat.

```powershell
mvn clean verify
```

A tesztek egy ideiglenes helyi titkot adnak meg, véletlenszerű helyi porton indítják el a szolgáltatást, tokent szereznek,
majd a hivatalos SDK-val felderítik és meghívják a köszöntőeszközt.
A folyamathoz nincs szükség Azure-hitelesítő adatokra vagy külső engedélyezési szolgáltatóra.
A build végén ennek kell megjelennie: `BUILD SUCCESS`. Ha a rendszer nem találja a Mavent vagy a Jávát,
telepítse a fent felsorolt verziókat, majd nyissa meg újra a terminált; ha a build sikertelen,
ne folytassa a kiszolgáló parancsával, hanem olvassa el az első Maven-hibaüzenetet.

## Futtatás helyben

Ebben a könyvtárban futtassa, a `OAUTH_CLIENT_SECRET` beállításával:

```powershell
mvn spring-boot:run
```

A szolgáltatás erre a címre csatlakozik: `127.0.0.1:8081`. Az MCP-átvitel csak loopback
Host és Origin fejléceket engedélyez. Hiányzó bearer token esetén 401-es válasz érkezik, benne egy
`WWW-Authenticate` kihívással, amely a védett erőforrás metaadataira mutat:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Egy másik PowerShell-terminálban állítsa be ugyanazt a helyi `OAUTH_CLIENT_SECRET`,
értéket, majd kérjen tokent anélkül, hogy fájlba írná:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Az engedélyezési kiszolgáló elutasítja a hiányzó vagy eltérő erőforrás-indikátorokat.
Az erőforrás-kiszolgáló csak az e demó kulcsával aláírt JWT-ket fogadja el,
a beállított kibocsátóval, az MCP-erőforrással mint célközönséggel és a szükséges hatókörrel.

`OAuthMcpProtocolTest.java` bemutatja, hogyan kell a tokent minden hivatalos
SDK-kéréshez csatolni:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Hívja meg a `client.discover()`, `client.tools().list()`függvényt, majd a
`client.tool("hello").arguments(Map.of()).call()`következik. A köszöntő
`Hello from MCP OAuth2 Demo!`; az eszköz eredménye ezt tartalmazza: `resultType: "complete"`.
Az erőforrások és a promptok üresek.

Ugyanazzal a memóriában tárolt `$token`értékkel az Inspectorban is ellenőrizheti a köszöntést:
Ehhez az opcionális lépéshez Node.js **26.14.0** és hálózati kapcsolat szükséges a megadott
Inspector-csomag letöltéséhez.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Adja meg explicit módon a protokoll korszakát, és ne tárolja a tokent fájlokban vagy a verzió-
kezelő rendszerben. `--stored-auth-only` megakadályozza a váratlan interaktív bejelentkezést; ez a
parancs közvetlenül adja meg a bearer tokent a böngészős OAuth használata helyett.
A befejezett eszközeredményben a következőre számíthat: `Hello from MCP OAuth2 Demo!` . Ha
401-es hibát kap, ellenőrizze, hogy fut-e a kiszolgáló, mindkét terminál ugyanazt a titkot használja-e,
és a tokent ehhez kérte-e: `http://127.0.0.1:8081/mcp`. Ha végzett, állítsa le a kiszolgálót
a Ctrl+C billentyűkombinációval.

## Ellenőrizze a tudását

Miért nem elegendő itt egy másik API-hoz kiadott hozzáférési token? A kiszolgáló
a token célközönségét a saját MCP-erőforrásával veti össze. A helyi példa
ellenőrzi ezt a határt, de nem hoz létre éles identitásszolgáltatást.

## Konténer

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

A konténer Java 25-öt használ. A közzétett gazdagépport továbbra is csak loopback-címen érhető el.
A konténer futtatása különáll a Maven-tesztektől. Abban a terminálban futtassa,
ahol a `OAUTH_CLIENT_SECRET` még be van állítva, majd a Ctrl+C billentyűkombinációval állítsa le.

A helyi vagy opcionális konténeres gyakorlat után törölje a változókat és a
környezeti beállítást minden PowerShell-terminálban:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Éles környezet és interaktív bejelentkezés

Interaktív kliensekhez használjon külső OAuth 2.1 engedélyezési kiszolgálót,
authorization code és PKCE használatával, kibocsátó-ellenőrzéssel, tartós kulcsokkal, rövid élettartamú,
erőforráshoz kötött tokenekkel és felügyelt hitelesítő adatokkal. A példa ügyfél-
hitelesítő adatok engedélyezési folyamata nem valósít meg böngészős bejelentkezést, PKCE-t, CIMD-t vagy DCR-t.
Dinamikus ügyfélregisztráció (DCR) ügyfelet regisztrál egy
kiszolgálón. Ez a demó nem továbbítja a modell-szolgáltatótól származó tokeneket az MCP-kiszolgálónak.
A PKCE a kért engedélyezési kódot ahhoz a klienshez köti, amelyik kérte; az S256
módszer az SHA-256 hashfüggvény használatával állít elő kihívást. A CIMD
(kliensazonosító-metaadatdokumentumok) közzétett metaadatokkal írnak le egy klienst.
A [Entra-lecke](../mcp-security-entra/README.md) részletesebben ismerteti az interaktív
folyamatot.

Ha módosítja a helyi címet, állítsa be a `DEMO_OAUTH_ISSUER` és a
`DEMO_OAUTH_RESOURCE` értékét a tokenkéréssel és a metaadatokkal összhangban, továbbá
ellenőrizze a HTTP-engedélyezési listákat. Ne tegye ki ezt a folyamaton belüli engedélyezési kiszolgálót
éles szolgáltatásként. Az élő Entra ID, a külső szolgáltatói, az Azure-beli telepítési
és a konténeres folyamatok külön, hitelesítő adatoktól függő ellenőrzést igényelnek.

Tekintse meg az [aktuális engedélyezési követelményeket](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Mi következik?

**Előző:** [egyszerű hitelesítés](../../03-GettingStarted/11-simple-auth/README.md) ·
**Következő:** [Microsoft Entra ID és MCP-engedélyezés](../mcp-security-entra/README.md).
Az [Azure-telepítési terv](./apimoauth.md) opcionális haladó témaként újra elővehető.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->