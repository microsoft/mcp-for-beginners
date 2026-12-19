# Microsoft Entra ID és MCP-engedélyezés

Ez a lecke a következőre vonatkozik: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A helyi Python-gyakorlatok a következő Python-verziót használják: **3.13.17**, `mcp` **2.3.0**, és
`azure-identity` **1.27.0**. A védett
[Java-példa](../mcp-oauth2-demo/README.md) a következő Java-verziót használja: **25.0.5.1+2**,
Spring AI **2.1.0**, és MCP Java SDK **2.2.0**.

**3. szakasz · Középhaladó · Becsült idő: 60–120 perc**, a beállítás
letöltések és felhő-erőforrások kiépítése nélkül. Először végezd el a következőket: [02. modul: biztonság](../../02-Security/README.md),
[egyszerű hitelesítés](../../03-GettingStarted/11-simple-auth/README.md),
és a [helyi OAuth-lecke](../mcp-oauth2-demo/README.md).

A Microsoft Entra ID egy identitásszolgáltató. Olyan tokeneket bocsát ki, amelyeket egy külön
konfigurált MCP-kiszolgáló tud ellenőrizni; önmagában az alkalmazás regisztrálása nem
véd meg egy végpontot.

Az alábbi folyamatban ezeket a kifejezéseket használjuk:

| Kifejezés | Jelentés |
| --- | --- |
| Kibocsátó | Az engedélyezési kiszolgáló, amely kibocsátotta a tokent |
| Célközönség | Az erőforrás, amelynek a token szól |
| Hatókör vagy szerepkör | Egy művelethez kért vagy megadott engedély |
| JWT | JSON Web Token, amely aláírt állításokat tartalmaz, például a kibocsátót és a célközönséget |
| OIDC | OpenID Connect, az OAuth-ra épülő identitási réteg |
| SSRF | Szerveroldali kéréshamisítás, amikor a szervert egy nem kívánt cím lekérésére veszik rá |
| PKCE | Proof Key for Code Exchange, amely az engedélyezési kódot az azt kérő klienshez köti |
| CIMD | Client ID Metadata Documents, az ügyfélregisztrációs adatok közzétételének egyik módja |
| DCR | Dynamic Client Registration, az aktuális MCP-specifikációban elavult regisztrációs mechanizmus |

## Tanulási célok

- Különböztesd meg a nyilvános és bizalmas OAuth-klienseket az MCP-kiszolgálóktól.
- Tervezd meg az Entra-regisztrációkat egy távoli MCP-erőforráshoz.
- Minden műveletnél ellenőrizd a célközönséget, a kibocsátót, a hatóköröket és az alkalmazásszerepköröket.
- Válaszd külön az MCP-engedélyezést a Foundry további hitelesítő adataitól.
- Hitelesítő adatokat igénylő üzembe helyezés előtt teszteld a helyi engedélyezési határokat.

## Szerepkörök és folyamat

Az MCP-kiszolgáló egy védett erőforrás. Az MCP-kliens hozzáférési tokent szerez
az adott erőforráshoz. Az Entra ID a külső identitás- és engedélyezési
szolgáltató; a modell egyik összetevő sem ezek közül.

Egy asztali vagy böngészőalkalmazás általában **nyilvános kliens**, attól függetlenül, hogy a
MCP-kiszolgáló helyi vagy távoli. Nem tud biztonságosan tárolni kliens-titkos kulcsot.
A védett hitelesítő adatokkal rendelkező démon **bizalmas kliens**. A kiszolgáló
helye önmagában nem határozza meg a kliens típusát.

Interaktív HTTP-kliens esetén:

1. Olvasd el a kiszolgáló 401-es kihívását és az RFC 9728 szerinti Protected Resource Metadata adatokat.
2. Fedezd fel a kiválasztott engedélyezési kiszolgálót ellenőrzött OAuth-/OIDC-metaadatok segítségével.
3. Használj előre regisztrált klienst vagy CIMD-t, ha a szolgáltató támogatja.
4. Kérj engedélyezési kódot PKCE S256-tal, állapotvédelmet és az
   RFC 8707 `resource` szerinti jelzőt ehhez az MCP-erőforráshoz.
5. A kód beváltása előtt hasonlítsd össze a jelen lévő engedélyezési válasz
   `iss` kibocsátóját a rögzített kibocsátóval, pontos egyezést követelve. Ha a metaadatok jelzik a kibocsátó
   támogatását, a hiányzó értéket is utasítsd el `iss` ugyanígy.
6. A tokenkérésben is add meg ugyanazt az erőforrás-jelzőt.
7. Minden MCP HTTP-kérésnél küldd el a célközönséghez kötött hozzáférési tokent.

Összehasonlítás előtt ne normalizáld az engedélyezési válasz kibocsátóját.
A hitelesítő adatokat a kibocsátó engedélyezési kiszolgálóhoz rendelve tárold, ne csupán a
kiszolgáló megjelenített nevéhez kötve. A DCR elavult; ha kompatibilitás miatt mégis fenntartod,
használd a megfelelő `application_type` és kibocsátóhoz kötött regisztrációt.

Az Entra-alkalmazásregisztrációk és a támogatott tokenparaméterek a
bérlőtől és a kiválasztott folyamattól függenek. Ellenőrizd az integrációt az aktuális
Entra- és MCP-útmutatások alapján; ne állíts protokollmegfelelőséget pusztán azért, mert egy
általános OAuth bearer token működik.

## Tudatosan konfigurálj távoli erőforrást

Regisztrálj egy erőforrás-alkalmazást, és tegyél közzé szűk hatókörű delegált
engedélyeket és/vagy alkalmazásszerepköröket. Regisztráld külön a klienst, a megfelelő
nyilvános vagy/bizalmas típussal és pontos átirányítási URI-kkal. Használj
bérlőspecifikus, megbízható kibocsátót, hacsak nem valósítottál meg és teszteltél kifejezetten
több-bérlős megbízhatósági szabályzatot.

Az erőforrás-kiszolgálónak ellenőriznie kell a JWT aláírását a kibocsátó
megbízható kulcsaival, továbbá a kibocsátót, a várt célközönséget, az időbeli állításokat és az egyes eszközökhöz szükséges hatóköröket vagy szerepköröket.
Nem elegendő bármilyen, egy ismerős bérlőtől származó tokent elfogadni.
Biztonságosan gyorsítótárazz kulcsokat, és támogasd azok rotációját; ne kapcsold ki az aláírás-
vagy érvényességi idő ellenőrzését, ha a metaadatok lekérése sikertelen.

Tegyél közzé helyes védetterőforrás-metaadatokat és hasznos kihívást az MCP-alkalmazásodon vagy átjáródon keresztül.
Az Entra-alkalmazás regisztrációja önmagában nem tesz közzé RFC 9728 szerinti metaadatokat az MCP-végponthoz.
—

## Átviteli és alkalmazásszintű vezérlők

A távoli végpontokat HTTPS-en szolgáld ki. Helyi HTTP esetén kötődj a `127.0.0.1` címhez:
és ellenőrizd a Host és Origin fejléceket kifejezett engedélyezőlisták alapján a DNS
újrakötésének mérséklésére. Az OAuth-/és CIMD-metaadatok lekérését SSRF-kockázati határként kezeld, beleértve az
átirányítások és a DNS újbóli feloldásának ellenőrzését.

Ne add tovább a bejövő Foundry- vagy Graph-tokent az MCP-nek, és ne továbbíts változatlanul egy MCP-tokent egy további erőforrásnak.
Szerezz be külön, engedélyezett hitelesítő adatot a további erőforráshoz.
Ha OAuth-proxyként működsz, a felsőbb szintű folyamat előtt kérd ki felhasználónkénti hozzájárulást
minden kliensnél; a meglévő felsőbb szintű hozzájárulási süti nem elegendő.

Az MCP állapotmentes: a kliensmetaadat nem személyazonosság. Ha az alkalmazás kérések között állapotot tárol,
kösd a hozzáférést az ellenőrzött hívóhoz, és minden használatkor ellenőrizd újra az
engedélyezést. Az 5. szakasz [biztonsági ellenőrzőlistája](../mcp-security/README.md)
részletesebben tárgyalja a fogantyúkat és a többfordulós kéréseket.

## Gyakorold az engedélyezési határok kezelését

Használd az [OAuth által védett MCP-köszöntő példát](../mcp-oauth2-demo/README.md) a metaadatok, a
erőforráshoz kötött tokenek, a kibocsátó/és a célközönség ellenőrzésének, valamint a korszerű eszközhívásoknak a megismeréséhez.
A folyamaton belüli engedélyezési kiszolgáló egy helyi, gépek közötti tesztkörnyezet,
**nem Entra ID,**, és nem valósít meg böngészős PKCE-t vagy CIMD-t.

A [Foundry-híd](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
a következőt használja: `DefaultAzureCredential` a különálló felhőkapcsolathoz, valamint egy hivatalos, korszerű MCP-klienst helyi alfolyamathoz. A tesztek a Foundryt
helyettesítőkkel szimulálják, és hitelesítő adatok nélkül vizsgálják a jóváhagyási és takarítási határokat.
—

A helyi gyakorlat nem terjed ki az élő Entra-bejelentkezésre, a bérlői hozzájárulásra, a külső
engedélyezési kiszolgáló felderítésére vagy az Azure-beli üzembe helyezésre. Ezekhez
konfigurált bérlőre és erőforrásokra van szükség. Mielőtt az üzembe helyezést
Entra ID által biztonságossá tettként írnád le, végezd el ezeket a teszteket.

## Gyakorlat

Dokumentáld a tervezett kibocsátót és az MCP-erőforrás URI-ját,/célközönségét, delegált hatóköreit vagy
alkalmazásszerepköreit, átirányítási URI-ját és kliens-típusát. Teszteld a hibás kibocsátót, a hibás
célközönséget, a lejárt tokent, a hiányzó hatókört, a megváltozott metaadatokat és az elutasított hozzájárulást.
Soha ne illessz be valódi tokeneket forráskódba, jegyzetfüzetekbe, tesztadatokba vagy hibajegyekbe.

Helyi ellenőrzéshez nézd meg újra az OAuth-minta `mvn clean verify` parancsát.
A tesztjeinek a következővel kell végződniük: `BUILD SUCCESS` és be kell mutatniuk az erőforráshoz kötött
engedélyezést Entra-bérlő nélkül. Ha a helyi ellenőrzés sikertelen, továbblépés előtt nézd meg a Maven
hibáját és az OAuth-lecke hibaelhárítási lépéseit.

## Ellenőrizd, mit tanultál

Egy érvényes, a bérlődtől származó token automatikusan engedélyezi az összes MCP-eszköz használatát?
Nem. A kiszolgálónak a megfelelő célközönséget is ellenőriznie kell, és vizsgálnia kell az egyes műveletekhez szükséges hatóköröket
vagy szerepköröket. A helyi gyakorlat nem ellenőriz egy
élő Entra-üzembe helyezést.

## Hivatkozások

- [MCP-engedélyezés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP biztonsági ajánlott eljárásai](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft identitásplatform](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra-hitelesítés](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Mi következik?

**Előző:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Következő:** [MCP-megvalósítások tesztelése](../../03-GettingStarted/08-testing/README.md),
majd üzembe helyezés.
Vedd át újra a [Foundry-ügynök integrációja](../mcp-foundry-agent-integration/README.md)
témát az 5. szakaszban.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->