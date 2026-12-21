# CIMD-hitelesítési példa

Ez a lecke a következőre irányul: [2026-07-28-as MCP-specifikáció][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Opcionális haladó labor. Becsült idő:** 60–120 perc, a beállítás nélkül,
a letöltések, a szolgáltató konfigurálása és a felhő-erőforrások létrehozása. Először végezze el a
[biztonsági leckét](../../README.md), [az egyszerű hitelesítésről szóló leckét](../../../03-GettingStarted/11-simple-auth/README.md),
és [az OAuth-leckét](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) is.
Ehhez a laborhoz kompatibilis külső engedélyezési szolgáltatóra és nyilvános
HTTPS-végpontra van szükség; a helyi tesztekhez nincs.
A [haladó kifejezések](../../README.md#terms-for-the-advanced-references)
definiálják a JWT-t, a PKCE-t és a kapcsolódó engedélyezési fogalmakat.

Ez a TypeScript minta összehasonlítja azt a két módot, ahogyan egy OAuth kliens identitást szerezhet
mielőtt hozzáférne egy védett MCP szerverhez:

- **Client ID Metadata dokumentumok (CIMD)** stabil HTTPS URL-t használnak, mint
  `client_id`. Ez az előnyben részesített mechanizmus azon kliensek és jogosultság-
  szerverek számára, amelyek között nincs előzetes kapcsolat.
- **Dinamikus kliensregisztráció (DCR)** a jogosultságszerverhez fordul, hogy
  futásidőben hozzon létre egy átlátszatlan kliensazonosítót. Az MCP `2026-07-28` csak 
  visszafelé kompatibilitás céljából tartja meg a DCR-t.

A példa az MCP TypeScript SDK v2 stabil verzióját és az állapotmentes
MCP `2026-07-28` -kérésmodellt használ. Külső OAuth 2.1/OpenID
Connect hitelesítési kiszolgálóhoz készült, például az Auth0-hoz. Az MCP-kiszolgáló erőforrás-
kiszolgáló: hozzáférési tokeneket érvényesít, de nem hitelesíti a felhasználókat, és nem bocsát ki
tokeneket.

**Cél:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript-kiszolgáló/kliens/mag **2.4.0**, Node-adapter **2.1.2**, és Express
adapter **2.0.2**. A kiszolgáló elutasítja a régi protokoll szerinti forgalmat; a tesztkliensek rögzítik a
verziót ahelyett, hogy engedélyeznék a régi protokollra való automatikus visszaállást. Kövesse a
[hitelesítési követelményeket](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
és [biztonsági bevált gyakorlatokat](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Tanulási célok

A minta elkészítésével képes leszel:

- Megmagyarázni, miért előnyösebb a CIMD a DCR-nél az új MCP kliensek esetében.
- Érvényes CIMD dokumentumot közzétenni egy nyilvános natív kliens számára.
- Beállítani egy MCP erőforrás szervert az OAuth felfedezéshez és JWT érvényesítéshez.
- Gyakorolni a CIMD és DCR használatát ugyanazzal az MCP és jogosultságszerverrel.
- Érvényesíteni egy OAuth scope-ot egy MCP eszközön belül.
- Meghatározni, mely felelősségek tartoznak a klienshez, az erőforrás szerverhez és
  a jogosultságszerverhez.

## Architektúra

```mermaid
flowchart LR
    Client[MCP ellenőr vagy kliens]
    CIMD[HTTPS kliens metaadat dokumentum]
    AS[OAuth engedélyező szerver]
    MCP[MCP erőforrás szerver]

    Client -->|CIMD: URL kliens_azonosító| AS
    AS -->|lekérdezés és ellenőrzés| CIMD
    Client -->|DCR fallback: POST regisztrációs_pont| AS
    AS -->|hozzáférési token| Client
    Client -->|Bearer token és MCP kérés| MCP
    MCP -->|kulcsok felfedezése és token ellenőrzése| AS
```

Az engedélyezési kiszolgáló választja ki és ellenőrzi a regisztrációs mechanizmust.
Az MCP-kiszolgáló csak az így létrejött, ellenőrzött `client_id` állítást látja. Egy HTTPS-URL
amely útvonallal rendelkezik, CIMD-azonosító alakú; ez nem bizonyítja, hogy a szolgáltató
ellenőrzött egy metaadatdokumentumot. Egy átlátszatlan azonosító nem elegendő a DCR bizonyítására, mert egy
előzetesen regisztrált kliens is használhat átlátszatlan azonosítót; az opcionális
`DCR_CLIENT_ID_PREFIX` beállítás szolgáltatóspecifikus demózási tippet ad.

## Regisztrációs prioritás

Az MCP kliensek, amelyek minden mechanizmust támogatnak, a következő sorrendet kövessék:

1. Használd az előre regisztrált kliensinformációkat, ha már elérhetőek.
2. Használd a CIMD-et, amikor a jogosultságszerver hirdeti,
   hogy `client_id_metadata_document_supported: true`.
3. Csak tartalék megoldásként használd a DCR-t, amikor a szerver hirdeti a
   `registration_endpoint` végpontot.
4. Kérdezd meg a felhasználót előre regisztrált kliensinformációkról, ha a fentiek közül egyik sem áll rendelkezésre.

## Projekt felépítés

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Előfeltételek

- Node.js **26.14.0 LTS** vagy újabb verziót. A szkriptek a következőt használják `--env-file` és `--import`.
- Egy OAuth 2.1/OpenID Connect-engedélyezési kiszolgáló, amely támogatja:
  - S256 PKCE-t használó engedélyezési kód folyamat.
  - OAuth Protected Resource Metadata és Resource Indicators.
  - JWT hozzáférési tokenek és JWKS-végpont.
  - CIMD, valamint DCR, ha össze szeretné hasonlítani a régi tartalékmegoldással.
- MCP Inspector **2.18.0** vagy egy másik, kifejezetten modern MCP `2026-07-28` ügyfél.
- A CIMD-dokumentum nyilvános HTTPS-URL-je. Fejlesztői alagút is megfelelő
  a laborhoz; éles környezetben használjon stabil domaint.

## Telepítés és tesztelés

A tároló gyökérkönyvtárából lépjen be a példakönyvtárba:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShellben használd `cd 02-Security\samples\cimd-dcr-auth` helyette. Ezután futtasd:

```bash
npm ci
npm run build
npm test
```

A tesztek ideiglenes helyi aláírókulcsokat, loopbackes tesztkibocsátót és ugyanazt a
HTTP-alkalmazást és JWT-ellenőrzőt használják, mint `npm start`. Nincs szükségük engedélyezési szerverhez tartozó fiókra.
Sikeres futás esetén egyetlen teszt sem bukik el.
A tesztek az alábbiakat ellenőrzik:

- A CIMD-dokumentum szerkezete és az URL-korlátozások.
- Az URL-ek és az átlátszatlan kliensazonosítók korrekt besorolása.
- A DCR-kérések és -válaszok kezelése.
- A nem biztonságos, nem loopback DCR-végpontok elutasítása.
- A JWT-aláírás, a kibocsátó, a közönség, a lejárat, a kliensazonosító és a hatókör ellenőrzése.
- A felderítés és mindkét eszköz tesztelése valódi HTTP-n keresztül, kézfogás vagy munkamenetfejlécek nélkül.
- `resultType`, privát gyorsítótárazási utasítások, kötelező HTTP-fejlécek és `-32022` hibák.
- Host-/és Origin-ellenőrzések, Bearer-tokenek feldolgozása, tokenelutasítás és HTTP- `403` hatókör-emelés.
- S256-os engedélyezési kódcsere az RFC 8707 szerint, `resource` és kibocsátó szerint kulcsolt
  hitelesítő adatokkal, a hivatalos SDK-kliens használatával. A tesztkörnyezet a felhasználói hozzájárulást szimulálja;
  ez nem interaktív böngészős vagy valódi szolgáltatónál történő bejelentkezési teszt.
- RFC 9207 szerinti ellenőrzések a kódcsere előtt, beleértve azt az esetet, amikor jelen van `iss` anélkül, hogy a
  támogatását hirdetnék, valamint azt, amikor hiányzik `iss` annak ellenére, hogy a támogatást hirdetik.
- Új regisztráció egy másik engedélyezési kiszolgáló kiválasztása után.

A fixture nem kér le nyilvános CIMD URL-t, és nem valósít meg éles
engedélyezési kiszolgálót. A nyilvános HTTPS-dokumentumok tárhelyét és a szolgáltatód hozzájárulását,
a CIMD ellenőrzését, a frissítési tokenekre vonatkozó szabályzatot és az irányítópult konfigurációját továbbra is
manuálisan kell ellenőrizni.

### Az Inspector integrációja

Állítsa be `INSPECTOR_CLI` értékét egy telepített vagy forrásból fordított Inspector
2.18.0-s CLI-belépési pontjának abszolút elérési útjára, majd futtassa:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Ez elindítja az elkülönített loopback szolgáltatásokat, és a tényleges Inspectort futtatja ezzel:
`--transport http --protocol-era modern --connect-timeout 15000`, majd kilistázza az
eszközöket, mindkét eszközt meghívja egy ellenőrzött teszt-JWT-vel, és mindent leállít.
Nem használja a mentett OAuth-állapotodat.

## Jogosultságszerver konfigurálása

A pontos vezérlőnevek szolgáltatónként eltérőek. Állítsd be a következő képességeket:

1. Hozzon létre egy API-t vagy erőforrás-kiszolgálót, amelynek azonosítója pontosan megegyezik az MCP
   URL-címével, beleértve `/mcp`, például `http://127.0.0.1:3001/mcp`.
2. Használjon RS256 hozzáférési tokeneket, és vegyen fel egy `client_id` vagy `azp` állítást.
3. Adja hozzá a `tool:greet` engedélyt vagy hatókört.
4. Engedélyezze a nyilvános natív kliensek számára az S256 PKCE-t használó engedélyezési kód folyamatot.
5. Engedélyezze a Client ID Metadata Documents funkciót.
6. Csak az összehasonlításhoz engedélyezze a dinamikus kliensregisztrációt.
7. Győződjön meg róla, hogy az engedélyezési kiszolgáló metaadatai meghirdetik a következőket:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` ha a DCR engedélyezve van
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` ha a válaszok
     tartalmazzák az RFC 9207-et `iss`

### Auth0 példa

Auth0 esetén engedélyezd a Client ID Metadata dokumentum regisztrációját, az OIDC Dinamikus
Alkalmazás Regisztrációt és az erőforrás paraméter kompatibilitást. Hozz létre egy API-t,
amelynek azonosítója pontosan az MCP URL, és add hozzá a `tool:greet` engedélyt.
Engedélyezd a teszt felhasználónak és harmadik fél klienseknek az engedély kérelmezését.

A szolgáltató irányítópultjai és funkciói idővel változnak. Ellenőrizd
a szolgáltató dokumentációját a beállítások használata előtt a laboron kívül.

## Minta konfigurálása

Hozd létre a `.env` fájlt a mintából:

```powershell
Copy-Item .env.example .env
```

Bash-kompatibilis shellekben:

```bash
cp .env.example .env
```

Állítsd be ezeket az értékeket:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Fontos részletek:

- Az `AUTHORIZATION_SERVER_ISSUER` pontosan meg kell egyezzen a jogosultságszerver metaadataiban
  felfedezett `issuer` értékkel, beleértve a lezáró perjelet is, ha van.
- Az `MCP_SERVER_URL` meg kell egyezzen a hozzáférési token célközönségével.
- A `CLIENT_METADATA_URL` HTTPS-t kell használjon, nem lehet gyökérút, és nyilvános URL-nek kell lennie,
  amely szolgálja a metaadat útvonalat. Lekérdezési string és fragmensek nem engedélyezettek,
  hogy az útvonal és a `client_id` azonos maradjon.
- Az `OAUTH_REDIRECT_URIS` egy vesszővel elválasztott engedélyezett lista. Az alapértelmezett az MCP
  Inspektor loopback callback-je.
- A `DCR_CLIENT_ID_PREFIX` opcionális és szolgáltatóspecifikus. Hagyd üresen, ha a
  szolgáltatódnak nincs megbízható DCR előtagja.

## CIMD dokumentum közzététele

Indíts alagutat, amely a nyilvános HTTPS eredetet továbbítja a `127.0.0.1:3001` címre.
Állítsd a `CLIENT_METADATA_URL` értékét erre az eredetre plusz `/client-metadata.json`, majd futtasd:

```bash
npm run build
npm start
```

Ellenőrizd mindkét felfedezési dokumentumot:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Az állapotvégpont a következőt adja vissza `{"status":"ok"}`; a metaadat-végpontok pedig a következőt adják vissza
JSON. Ellenőrizze a `client_id` értékét az ügyfél-metaadatokban, valamint az erőforrás-azonosítót
a védett erőforrás-metaadatokban, majd vesse össze őket a konfigurált URL-ekkel.

A nyilvános HTTPS metaadat URL által visszaadott `client_id` byte-pontosan
egyezzen meg ezzel az URL-lel. A jogosultságszervernek ellenőriznie kell a dokumentumot és
annak átirányítási URI-ját a token kiadása előtt.

> [!NOTE]
> A minta egyetlen folyamatban hosztolja a kliens dokumentumot és az MCP erőforrás szervert,
> hogy a labor kicsi maradjon. Éles környezetben az MCP kliens birtokolja és hosztolja
> a CIMD dokumentumát függetlenül az erőforrás szervertől.

## CIMD és DCR összehasonlítása

Indítsd el az MCP Inspektort:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Használd a Streamable HTTP-t, és csatlakozz a `http://127.0.0.1:3001/mcp`.
Az Inspector 2.18.0-t **modern** protokollmódban használd; ne válaszd az automatikus
örökölt tartalékmegoldást. Ha a regiszter még nem tette közzé a 2.18.0-s verziót, használd a
[hivatalos kiadási forrást](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
ahelyett, hogy egy régebbi Inspectort használnál.

### CIMD (preferált)

1. Adja meg a nyilvános `CLIENT_METADATA_URL` OAuth Client ID-ként.
2. Igényelje `tool:greet` valamint a szolgáltató által megkövetelt identitási hatóköröket.
3. Fejezze be a bejelentkezést és a hozzájárulást.
4. Hívja meg `registration-info`. Az eredmény: `mechanism: "cimd"`.
5. Hívja meg `greet` a(z) `{"name":"Ada"}`. A(z) `tool:greet`, a szöveges eredménye pedig
   `Hello, Ada.` E hatókör nélkül a szerver ehelyett kihívással válaszol a kérésre.

### DCR (Kompatibilitási tartalék)

1. Törölje az Inspector mentett OAuth állapotát.
2. Az OAuth Ügyfélazonosítót hagyja üresen, hogy az Inspector használhassa a bejelentett
   `registration_endpoint`-et.
3. Fejezze be a bejelentkezést és az elfogadást.
4. Hívja meg a `registration-info`-t.
5. Ha a `DCR_CLIENT_ID_PREFIX` megegyezik a szolgáltató által generált azonosítókkal, az eszköz
   `mechanism: "dcr"` értéket jelez; különben helyesen a
   `opaque-client-id`-t jelenti.

A regisztrációs kérelmet közvetlenül is bemutathatja:

```bash
npm run build
npm run register:dcr
```

A segédprogram kiírja a visszakapott ügyfélazonosítót, de soha nem írja ki az ügyfél titkát.
Bármely visszakapott titkot tekintsen érzékeny adatnak, és tárolja megfelelő titoktárolóban.

## Hibaelhárítás

- **Hiányzó környezeti változó:** Ellenőrizd a `.env` értékét a `.env.example` és a
  majd indítsd újra a kiszolgálót. Segítségkéréskor ne ossz meg tokeneket vagy titkokat.
- **A kibocsátó vagy a célközönség nem egyezik:** Hasonlítsd össze pontosan a beállított kibocsátót,
  beleértve a záró perjelet is, a szolgáltató metaadataival. A token célközönségének
  meg kell egyeznie `MCP_SERVER_URL`, beleértve `/mcp`.
- **Nem elegendő hatókör:** Kérj `tool:greet` a szolgáltatótól, és szerezz be egy
  új tokent a hívás előtt `greet`.
- **A CIMD lekérése nem történik meg:** Ellenőrizd, hogy a nyilvános HTTPS-metaadat-URL
  elérhető-e a szolgáltató számára, és pontosan megegyezik-e az általa visszaadott `client_id`.
  A szolgáltatói támogatás és a hozzájárulási beállítások eltérőek lehetnek.
- **Az Inspector-csomag nem érhető el:** Használd a fent hivatkozott hivatalos forráskiadást
  ; a helyi tesztcsomag futtatásához nincs szükség az Inspectorra.

Állítsd le a szervert a Ctrl+C billentyűkombinációval, és ha végeztél, állítsd le a fejlesztői tunnelt is.

## Eszközök

| Eszköz | Szükséges jogosultság | Cél |
| --- | --- | --- |
| `registration-info` | Ellenőrzött ügyfél | Jelentse az ügyfélazonosító típust |
| `greet` | `tool:greet` | Mutassa be az eszközspecifikus engedélyezést |

## Biztonsági megjegyzések

- A JWT-aláírásokat az engedélyezési kiszolgáló JWKS-végpontján keresztül ellenőrizd.
- Követelj meg pontos egyezést a kibocsátó és a közönség tekintetében.
- Követeld meg a lejárati időre és az ügyfélazonosítóra vonatkozó claim-eket.
- Soha ne fogadj el más erőforráshoz kibocsátott tokent.
- Soha ne add tovább az MCP-tokent egy további API-nak.
- A DCR-hitelesítő adatokat tartsd ahhoz a kibocsátóhoz kötve, amely létrehozta őket.
- A tokeneket és regisztrációkat kibocsátó szerint kulcsold; regisztrálj újra, amikor módosítod
  az engedélyezési kiszolgálókat. A kód beváltása előtt hasonlíts össze minden jelen lévő
  `iss` értéket pontosan az átirányítás előtt rögzített kibocsátóval, még akkor is, ha azt nem
  hirdették meg. Utasítsd el a hiányzó kibocsátót `iss` ha a metaadatok támogatást hirdetnek.
- A CIMD átirányítási URI-kat pontos egyezéssel ellenőrizd.
- Alkalmazz SSRF-védelmet, amikor egy engedélyezési kiszolgáló CIMD URL-eket kér le.
- Az OAuth/CIMD-lekérésekre vonatkozó feloldottcím- és átirányítási szabályokat érvényesítsd, és korlátozd a
  válaszméreteket/időtúllépéseket, valamint a hálózati kimenő forgalmat. Ez a helyi labor a
  beállított végpontok sémáját és a kibocsátó azonosságát ellenőrzi, nem pedig általános célú SSRF-
  szabályzatot tetszőleges nyilvános metaadatokhoz.
- Az engedélyezési és metaadat-végpontokhoz loopbacken kívül használj HTTPS-t
  fejlesztés során.
- Ne következtess DCR-re egy átlátszatlan ügyfélazonosítóból, hacsak a szolgáltató nem dokumentál egy
  megbízható azonosító-konvenciót.

## Jelenlegi vezetékviselkedés

Minden kérés tartalmazza a fenntartott protokollverziót, az ügyfél-információkat és a képességeket
a `_meta`mezőben. A HTTP ezenfelül megköveteli a `MCP-Protocol-Version`, `Mcp-Method`,
és `Mcp-Name` a `tools/call`esetében. Az SDK biztosítja és ellenőrzi ezeket a mezőket.
Használd `server/discover`, ne pedig `initialize`; a GET és DELETE metódusok pedig ezt adják vissza `405`.
A szerver ellenőrzi a `Host` és a megadott `Origin`fejlécet, ellenőrzi az egyes JWT-ket, és
kihívást küld a `greet` számára a `403 insufficient_scope` használatával, szükség esetén a meghívás előtt.
`registration-info` továbbra is működik ellenőrzött tokennel, amelyből hiányzik a `tool:greet`.

Az SDK kibocsátja `resultType: "complete"` és alapértelmezés szerint gyorsítótárazható felderítési/lista
eredményeket `ttlMs: 0`, `cacheScope: "private"`. Ez a példa eszközöket hirdet
kizárólag: nincsenek megvalósítva erőforrások, promptok, feliratkozások vagy MRTR-interakciók.
Az MRTR esetében explicit állapotkezelők, fájlrendszer-izoláció és kérésenkénti naplózási
útmutatásért lásd a [modul ellenőrzőlistáját](../../README.md#secure-the-current-request-model).

### Korábbi jegyzetek

[A Roots, Sampling, Logging és DCR elavultnak minősül, nem távolították el őket](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Az opcionális DCR-segédeszköz összehasonlítja a regisztrációs mechanizmusokat; nem teszi lehetővé a
régi MCP-protokoll kiszolgálását. Új kliensek esetén részesítsd előnyben a CIMD-t vagy az előzetes regisztrációt.

## Hivatkozások

- [MCP engedélyezési specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP ügyfélregisztráció](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP biztonsági legjobb gyakorlatok](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 engedélyezési útmutató](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dinamikus Ügyfélregisztráció (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Ügyfélazonosító Metaadat dokumentum tervezet](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Elismerés

A párhuzamos oktatási megközelítés a
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd) ihlette. Ez a
minta egy eredeti, szolgáltató-független megvalósítás, amely az MCP TypeScript SDK v2 hivatalos
verziójával készült ehhez a tananyaghoz.

## Amit megtanultál

A helyi szerver minden kérésnél ellenőrzi a tokeneket, és megköveteli `tool:greet`
a `greet`. A CIMD és a DCR az ügyfél azonosításának vagy regisztrálásának módjai; egyik sem
helyettesíti az erőforrás-kiszolgáló tokenellenőrzését vagy engedélyezését.

## Folytasd az utadat

**Előző:** [Biztonsági lecke](../../README.md) és
[OAuth-lecke](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Következő:** [Microsoft Entra-biztonság](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->