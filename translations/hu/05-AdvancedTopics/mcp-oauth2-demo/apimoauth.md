# OAuth-védelemmel ellátott MCP-telepítés megtervezése az Azure-ban

Ez a lecke [az MCP-specifikáció 2026-07-28-as kiadására összpontosít](https://modelcontextprotocol.io/specification/2026-07-28).
Az Azure Container Apps futtatja a konténert; az Azure API Management (APIM) az
átjáró az MCP-végpontja előtt.

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítást, a letöltéseket,
és a felhő kiépítését nem számítva. Először végezze el [a 02. modul biztonsági részét](../../02-Security/README.md),
a [helyi OAuth-leckét](README.md), és a [09. modult](../../09-CaseStudy/README.md).
Az APIM egy átjáró, amely hitelesíteni és továbbítani tudja a kéréseket, mielőtt azok elérnék
a háttérrendszerét; nem helyettesíti a háttérrendszer jogosultság-ellenőrzéseit.
A kereszt-eredetű erőforrás-megosztás (CORS) határozza meg, hogy mely böngészőbeli eredetek olvashatják
a válaszokat; nem helyettesíti az engedélyezést.
Az OpenID Connect (OIDC) az OAuthra épülő identitási réteg.

> [!IMPORTANT]
> Ez a függelék telepítéstervezési ellenőrzőlista, nem pedig tesztelt Azure
> telepítési útmutató. A változatlan helyi bemutató nem
> áll készen a nyilvános bejövő forgalom fogadására. Nem teszteltek Container Appot, APIM-szabályzatot, külső identitásszolgáltatót
> vagy felhőbeli hitelesítő adatokat a helyi tesztek során.

## Mit fogsz megtanulni

- Azonosítsa a nyilvános MCP-erőforrást és az engedélyezési kiszolgáló kibocsátóját.
- Ismertesse az átjárónál és a háttérrendszernél szükséges ellenőrzéseket.
- Tervezzen átvételi teszteket, mielőtt egy telepítést éles környezetben használatra késznek nyilvánít.

## Célverziók és tesztelt forrás

| Összetevő | Cél |
|---|---|
| MCP-specifikáció | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Lásd [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Kezdd a [helyi beállítással és az Inspector útmutatójával](README.md). A tényleges
megvalósítás a mérvadó, nem pedig egy második konfigurációs példa:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) regisztrálja
  az üdvözlő eszközt és a loopback Host/Origin-engedélylistákat.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  elkülöníti az engedélyezési kiszolgáló és az erőforrás-kiszolgáló szűrőit, közzéteszi
  a védett erőforrás metaadatait, és ellenőrzi a kibocsátót, az erőforrás közönségét és a hatókört.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) meghatározza
  a helyi kibocsátót, erőforrást és portot.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  teszteli a helyi tokenkiadást, a metaadatokat, a hitelesített MCP-hívásokat és
  az átviteli elutasítási eseteket.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  ellenőrzi az ügyfél konfigurációját, és elutasítja a hibás JWT-kibocsítókat és -közönségeket.

Ezek a tesztek nem bizonyítják, hogy egy átjáró megőrzi ugyanazt a működést.
Ez a gyakorlat nem biztosít telepíthető APIM-szabályzatot.

## Válassza ki a nyilvános erőforrást és a kibocsátót

A **kibocsátó** azonosítja a tokeneket aláíró engedélyezési kiszolgálót.
A **erőforrásközönség** azonosítja azt az API-t, amelyhez a token hozzáférést biztosíthat. Egy ügyfélazonosító
azonosítja a hívó alkalmazást; nem az MCP erőforrásközönsége.

Például az alábbiak tervezési helyőrzők, nem élesben használt végpontok:

| Beállítás | Példa | Kötelező egyezés |
|---|---|---|
| Nyilvános MCP-erőforrás | `https://mcp.example.com/mcp` | Az ügyfél `resource` paramétere, JWT-közönsége, APIM-közönség-ellenőrzése és háttérrendszeri közönség-ellenőrzése |
| Hitelesítési kiszolgáló kibocsátója | `https://login.example.com/tenant` | Szolgáltatói metaadatok, JWT-kibocsátó, APIM-megbízhatóság és háttérrendszeri megbízhatóság |
| Kötelező jogosultság | `mcp.access` | Tokenjogosultságok, valamint az átjáró és a/háttérrendszeri engedélyezési szabályok |
| Védett erőforrás metaadatai | Az MCP-kihívás által közzétett nyilvános HTTPS-URL | A metaadat `resource` a nyilvános MCP-erőforrás; `authorization_servers` nevezi meg a megbízható kibocsátót |

A nyilvános MCP-erőforrás URI-ját használd audience értékként akkor is, ha az APIM egy
másik privát háttérkiszolgáló-gazdagépnévhez csatlakozik. Tartsd következetesen ezeket az értékeket, ahelyett, hogy
gyengítenéd az ellenőrzést, hogy az elfogadjon egy ügyfél-azonosítót vagy egy másik API-hoz tartozó tokent.

A példa helyi, kliens-hitelesítő adatokon alapuló engedélyezési folyamatot és memóriában tárolt kliensregisztert
valamint indításkor generált aláírókulcsokat használ. A `DEMO_OAUTH_ISSUER` vagy
`DEMO_OAUTH_RESOURCE` módosítása megváltoztatja a demócímeket; a példa nem integrál külső
identitásszolgáltatót, nem tárol tartósan kulcsokat, és nem állít be éles környezethez szükséges bizalmi kapcsolatot.

Éles környezethez valósítson meg és validáljon egy dedikált engedélyezési szerverrel való
integrációt tartós kulcsrotációval és hitelesítőadat-kezeléssel az üzembe helyezés előtt.
Az interaktív klienseknek OAuth 2.1-es engedélyezési kódra van szükségük
PKCE-vel, az engedélyezési válasz kibocsátójának validálásával és az aktuális kliensregisztrációs
követelményekkel, a CIMD-t előnyben részesítve az elavult DCR-rel szemben. A helyi gépek közötti
bemutató nem valósítja meg ezeket az interaktív folyamatokat. Kövesse a
[jelenlegi MCP-engedélyezési követelményeket](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## A Container App határának előkészítése

Használjon önálló konténeralkalmazást ehhez az egyéni Java-kiszolgálóhoz. Egy konténer üzemeltetése
nem biztosít automatikusan MCP-engedélyezést, és nem is frissíti azt.

1. Építse fel és ellenőrizze helyben a projektet a [README](README.md)segítségével, majd
   készítse el a [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) fájlt Dockerrel rendelkező környezetben. A konténer
   futtatását a helyi Maven-tesztek nem fedik le.
2. Tervezzen az ingresshez olyan célportot, mint a **8081**, amely megfelel ennek a mintának. Az alapértelmezett
   `SERVER_ADDRESS=127.0.0.1` nem érhető el konténerport-továbbítással.
   A konténeren belüli kötés `SERVER_ADDRESS=0.0.0.0` szükséges az ingresshez,
   de ettől az alkalmazás még nem lesz nyilvánosan használható.
3. Tartsa meg az SDK fejlécellenőrzőjét. Cserélje le a kizárólag helyi engedélyezési listáit
   felülvizsgált, kifejezett háttér-/átjáró Host-értékekre és jóváhagyott böngésző-Originökre
   a választott topológiához. Ne távolítsa el az ellenőrzést, és ne használjon korlátozás nélküli
   helyettesítő karaktereket az útválasztás működésre bírásához. Továbbított fejlécekben csak az Ön által felügyelt
   átjáró esetében bízzon.
4. Részesítse előnyben az APIM által elérhető privát háttérkiszolgálót, vagy korlátozza a háttérkiszolgáló ingressét a
   kívánt átjáróhálózatra. Ne tegye nyilvánosan
   elérhetővé a Container Appot pusztán az átjáró konfigurációjának egyszerűsítése érdekében.
5. Követeljen meg HTTPS-t a nyilvános peremen, és ellenőrizze a háttérkiszolgáló TLS-tanúsítványait.
   A hitelesítő adatokat felügyelt titkokban vagy Key Vaultban tárolja, ne képrétegekben,
   parancsokban vagy forrásfájlokban.
6. A replikák hozzáadása előtt rendezze a kulcsok tartósságát és a szolgáltatói integrációt.
   A változatlan demó folyamatonkénti aláírókulcsai nem jelentenek megosztott identitásszolgáltatást,
   és újraindításkor megváltoznak.

A támogatott üzemeltetési és ingresslehetőségekről lásd
[MCP a Container Apps szolgáltatásban](https://learn.microsoft.com/azure/container-apps/mcp-overview)
és [Container Apps ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Az APIM-határ konfigurálása

Az APIM használatával védje és irányítsa a meglévő MCP HTTP-végpontot. Ne feltételezze
hogy egy felügyelt MCP-funkció engedélyezése frissíti a háttérprotokollt.

**Ellenőrzés mindkét határon.** Állítson be megfelelő tokenellenőrzési
szabályzatot a megbízható aláírás, a kibocsátó, a lejárat és a nyilvános MCP-célközönség ellenőrzésére,
valamint a kötelező engedély ellenőrzésére, mielőtt továbbítja az eszközkéréseket. Igazítsa a szolgáltató
tényleges hatókör- vagy alkalmazásengedély-állításformátumához. Tartsa engedélyezve a háttérrendszer JWT- és
engedélyellenőrzését akkor is, ha az APIM ugyanazt a kérést ellenőrzi.

Az APIM `validate-jwt` szabályzata használhatja egy szolgáltató OpenID Connect-felderítési
dokumentumát az aláírókulcsok megkeresésére. Használd a tényleges szolgáltató által támogatott metaadatokat
és kulcsrotációs konfigurációt. Ez a bemutató nem engedélyezi az OIDC-felderítést:
ne feltételezd, hogy `/.well-known/openid-configuration` létezik, és ne keverd össze
az engedélyezési kiszolgáló felderítését az MCP védett erőforrás-metaadataival.

**Tartsd elérhetően a felderítést.** Irányítsd a védett erőforrás metaadatait anélkül, hogy
megkövetelnéd az ügyfelek által éppen megszerezni próbált hozzáférési tokent. Őrizd meg a 401-es
`WWW-Authenticate` kihívást és annak `resource_metadata` URL-címét. A kihívás
és a metaadatok elérhető, nyilvános HTTPS-URL-eket tartalmazzanak, ne loopback- vagy
privát konténercímeket. Ha az APIM elutasít egy kérést, mielőtt az elérné
a háttérrendszert, az APIM saját 401-es válaszának kell tartalmaznia a megfelelő metaadat-kihívást.
Az engedélyezési kiszolgáló felderítési és tokenvégpontjait tartsd az MCP-eszköz
útvonalának hozzáférésitoken-követelményén kívül; a tokenvégpont továbbra is megköveteli a saját
szolgáltatójának klienshitelesítését.

Az egyesített helyi demó a metaadat-kihívását a helyi kibocsátó alapján állítja össze
mert mindkét szerepkör ugyanazt az origint használja. Az engedélyezési kiszolgáló
és az MCP-erőforrás szétválasztása megköveteli ennek a logikának az átalakítását, valamint annak a
gatewayen keresztüli tesztelését; önmagában a cím tulajdonságainak megváltoztatása nem elegendő.

**Őrizze meg a protokollt.** Továbbítsa a POST-kérést `/mcp`, a JSON-törzset is beleértve
kérésenkénti `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, valamint a
kötelező tartalomegyeztetési fejléceket. Őrizze meg a JSON-RPC-hibákat és a streamelt
POST-válaszokat anélkül, hogy bejelentkezési HTML-lel helyettesítené őket, vagy a folyamatjelzéseket a
befejezésig pufferelné, vagy nem megfelelő időkorlátot szabna. Ne adjon hozzá indítási kézfogást,
munkamenet-fejlécet vagy folytatható GET-átvitelt. Ne használjon közös gyorsítótárat a hitelesített
MCP-eredmények hívók közötti tárolására.

**Ne továbbíts át nem kapcsolódó tokeneket.** Ugyanaz az MCP-erőforráshoz kötött bearer
token áthaladhat az APIM-en a saját MCP-háttérrendszeréhez, ahol ismét ellenőrzik.
Ez átjárói továbbítás egyetlen logikai erőforráshoz, nem pedig engedély arra, hogy elfogadj
egy másik API-hoz kiadott tokent, vagy továbbítsd azt egy downstream szolgáltatásnak. Szerezz
külön engedélyezett, megfelelő célra címzett hitelesítő adatokat a downstream hívásokhoz.
Soha ne tiltsd le a háttérrendszer validálását, és ne helyettesítsd az audience-ellenőrzéseket azért, hogy egy tokent
elfogadjanak.

Lásd [az MCP-hozzáférés biztonságossá tétele az APIM-ben](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
és a [validate-jwt szabályzat referenciája](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Telepítési átvételi ellenőrzőlista

Futtassa le ezeket az ellenőrzéseket a nyilvános átjárón, és rögzítse a tényleges parancsokat
és kimeneteket, mielőtt működőként írná le a telepítést:

- A hiányzó token 401-es választ eredményez egy elérhető védett erőforrás metaadataira mutató
  kihívással; a metaadatok azonosítják a nyilvános erőforrást és a megbízható kibocsátót.
- A hibás kibocsátó, célközönség, jogosultságok, lejárt tokenek és érvénytelen aláírások
  elutasításra kerülnek mind az APIM, mind a háttérrendszer által. Nincs olyan alternatív útvonal, amely megkerülné az ellenőrzéseket.
- Az aktuális protokollt használó, engedélyezett kliens felderíti a kiszolgálót, kilistázza és meghívja
  `hello`, és megkapja a várt üdvözlést az APIM-en keresztül.
- A nyers válaszok megőrzik `resultType`; a nem támogatott verziók elutasításra kerülnek;
  Origin// Host-védelem és a kizárólag POST-kérésekre vonatkozó működés továbbra is hatékony.
- A streamelés, ahol alkalmazzák, megőrzi az előrehaladást és a befejezést. Az átjáró gyorsítótárazása,
  a CORS, a hibaszabályzatok és az időkorlátok nem módosítják az MCP-szerződést.
- Az újraindítás, az aláírókulcsok rotációja és a replikatesztek megőrzik a kívánt
  jogosultságkezelési működést anélkül, hogy tokenek kerülnének a naplókba.

A helyi Java- és Inspector-eredmények csak a helyi mintára érvényesek; nem
határozzák meg az Azure-beli üzembe helyezés viselkedését. Ellenőrizze az Azure-erőforrásokat, az útválasztást, a szabályzatokat,
a szolgáltató megbízhatóságát és az üzembe helyezés költségeit a saját konfigurált üzembe helyezése alapján.

## Ellenőrzés és következő lépés

Ha az átjáró ellenőrzi a tokent, elhagyhatja-e a háttérrendszer a saját, a token célközönségére és
jogosultságaira vonatkozó ellenőrzéseit? Nem. Mindkét határponton érvényesítse és ellenőrizze a jogosultságokat.
Ez a függelék tervezési feladat, nem telepítési útmutató. Térjen vissza a
[haladó témák jegyzékéhez](../README.md) egy másik 5. szakaszbeli téma kiválasztásához.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->