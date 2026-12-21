# Biztosítsd egy fejlett MCP-alkalmazás biztonságát

Ez a lecke a következőkre összpontosít: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A Python-példák a következőt használják: **3.13.17** és `mcp` **2.3.0**. A védett Java-minta a következőket használja:
a Java **25.0.5.1+2**, a Spring AI **2.1.0**, és az MCP Java SDK **2.2.0**.
Lásd a [Python-verziórögzítéseket](../../../../05-AdvancedTopics/requirements.txt) és az
[OAuth-mintát](../mcp-oauth2-demo/README.md) a teljes beállításért.

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, letöltések
és felhő-erőforrások kiépítése nélkül. Először végezd el a [02. modul biztonsági leckéjét](../../02-Security/README.md),
[az egyszerű hitelesítést](../../03-GettingStarted/11-simple-auth/README.md),
és az [OAuth](../mcp-oauth2-demo/README.md) valamint az
[Entra ID](../mcp-security-entra/README.md) leckéket a 3. szakaszban.

A hozzáférés-vezérlési döntés arra ad választ, hogy egy hitelesített hívó végrehajthat-e
egy műveletet. A hozzájárulás egy személy engedélyét rögzíti; nem helyettesíti
a szerveroldali hozzáférés-vezérlési ellenőrzést. A szerveroldali kéréshamisítás (SSRF) akkor fordul elő,
amikor egy támadó arra készteti a szervert, hogy egy nem kívánt hálózati célhelyet keressen fel.
A webhelyek közötti kéréshamisítás (CSRF) arra veszi rá a böngészőt, hogy nem kívánt
kérést küldjön a felhasználó meglévő hitelesítő adataival.
A több oda-vissza kört igénylő kérés (MRTR) lehetővé teszi, hogy a szerver bemenetet kérjen, mielőtt a kliens
a válasszal újrapróbálja a műveletet.

## Tanulási célok

- A hitelesítés, a hozzáférés-vezérlés, a hozzájárulás és a modellbiztonság elkülönítése.
- A jelenlegi OAuth-felderítési és erőforráshoz kötött tokenkövetelmények alkalmazása.
- A megtévesztett helyettes, a tokenek átengedése, az SSRF és a fogantyúkkal való visszaélés megelőzése.
- Az eszközök végrehajtásának korlátozása és a lekért utasítások nem megbízható adatként kezelése.
- Üzemeltetési felügyeleti és ellátásilánc-ellenőrzések megtervezése, a lefedettség túlzó állításai nélkül.

## A bizalmi határok azonosítása

Egy MCP-gazdagép olyan klienskomponenseket tartalmaz, amelyek szerverekkel kommunikálnak. Egy modell
javasolhat eszközhívást, de a szabályzat betartásáért továbbra is a gazdagép és a szerver felel.
Az eszközleírások, az utasítások és a kimeneti megjegyzések nem jelentenek hozzáférés-vezérlést.
Hitelesítsd a hívót, ellenőrizd a művelethez szükséges jogosultságokat, érvényesítsd az argumentumokat,
szerezd be a szükséges hozzájárulást, és csak ezután hajtsd végre a műveletet.

stdio esetén a gazdagép elindít egy helyi folyamatot, és a hitelesítő adatokat a környezetén
vagy titokkezelő mechanizmusán keresztül adja át. A HTTP OAuth-folyamatok nem a stdio
hitelesítési mechanizmusai. A helyi folyamatnak is szüksége van fájlrendszer-izolációra,
a legkisebb jogosultság elvének érvényesítésére és ellenőrzött indítási konfigurációra.

## HTTP-hozzáférés-vezérlési ellenőrzőlista

Használd a normatív
[hozzáférés-vezérlési specifikációt](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a
[biztonsági ajánlásokkal](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Határ | Kötelező megvalósítási viselkedés |
| --- | --- |
| Erőforrás-felderítés | RFC 9728-metaadatok és nyilvános 401-es kihívás |
| Kibocsátó felderítése | Érvényesítsd az RFC 8414 szerinti/OpenID Connect-kibocsátói metaadatokat |
| Böngészős folyamat | PKCE S256, state és pontosan regisztrált átirányítási URI-k |
| Token célzása | RFC 8707 `resource` a kanonikus MCP-erőforráshoz |
| Engedélyezési válasz | Kösd a várt kibocsátóhoz; érvényesítsd a megadott `iss` |
| Meghirdetett `iss` támogatást | Utasítsd el, ha hiányzik `iss` ha a támogatás meg van hirdetve |
| Tokenérvényesítés | Aláírás, kibocsátó, célközönség, lejárat, hatókörök vagy szerepkörök |
| Hitelesítő adatok tárolása | Különítsd el a hitelesítő adatokat az engedélyezési kiszolgáló kibocsátója szerint |
| Kliensregisztráció | CIMD vagy előzetes regisztráció; a DCR elavult |

Interaktív kliensekhez használd a PKCE S256-tal kombinált engedélyezési kód folyamatot. Küldd el az
RFC 8707-et `resource` mind az engedélyezési, mind a tokenkérésben. Rögzítsd a
várt kibocsátót a PKCE-tranzakcióhoz, és a kód beváltása előtt, pontos karakterlánc-összehasonlítással vesd össze a megadott válaszban szereplő kibocsátóval
`iss` a kód beváltása előtt, pontos karakterlánc-összehasonlítással. Ha a metaadat beállítja a
`authorization_response_iss_parameter_supported: true`értéket, utasítsd el a hiányzó
`iss` értéket is. Minden erőforráskérésnél érvényesítsd a tokent és a műveletspecifikus jogosultságokat,
ne csak a felderítés során.

Részesítsd előnyben a Client ID Metadata Documents megoldást (CIMD) ott, ahol támogatott, vagy használd az
előzetes regisztrációt. Kibocsátóváltás után ne használd újra a kliens hitelesítő adatait.

A CIMD nem teszi biztonságossá az önkényes HTTPS-metaadatokat. Korlátozd a letöltés méretét és időtartamát,
érvényesítsd az átirányításokat, oldd fel és érvényesítsd újra a célcímeket, és tiltsd a
privát, loopback, link-local és felhő-metaadatokhoz tartozó célpontokat, kivéve, ha azokat külön
helyi fejlesztési szabályzat kifejezetten engedélyezi. Ugyanezeket az SSRF-
ellenőrzéseket alkalmazd az erőforrás-metaadatokra, a kibocsátói metaadatokra és az eszközök által kezdeményezett URL-lekérésekre is.

A nyilvános kliensek nem tudnak titokban tartani kliens-titkot. A bizalmas klienseknek védeniük kell
a hitelesítő adataikat, lehetőleg felügyelt identitás vagy biztonságos hitelesítőadat-
tároló használatával. Ne használd hitelesítésként azt, hogy a modell képes megismételni egy titkot.

## Nincs tokenátengedés

Az MCP-szervernek el kell utasítania azokat a tokeneket, amelyeket nem a saját erőforrásához tartozó célközönség számára bocsátottak ki.
Ne fogadj el Microsoft Graphhoz vagy Foundryhoz szánt tokent, és ne továbbítsd
változatlanul. Szerezz külön hitelesítő adatot egy kifejezetten
engedélyezett tokenváltási, delegált vagy munkaterhelési identitáson alapuló folyamaton keresztül. Érvényesítsd az
MCP-művelet hozzáférés-vezérlését és a downstream API hozzáférés-vezérlését is.

OAuth-proxyként működve kérj **kliensenkénti hozzájárulást** a megkezdés előtt
az upstream folyamathoz. Kösd a hozzájárulást a felhasználóhoz, a kliensazonosítóhoz, a hatókörökhöz és a pontos
átirányítási URI-hoz. Az upstream szolgáltató meglévő hozzájárulási sütije nem ad engedélyt
egy újonnan regisztrált MCP-kliens számára. Használj CSRF-védelmet, egyszer használatos state-et, biztonságos
sütiket és kattintásbeágyazás elleni védelmet a böngészős hozzájárulási folyamatban.

## Az állapotmentesség nem jelent jogosultságmentességet

A jelenlegi alapprotokollban nincs protokoll-munkamenet vagy inicializálási kézfogás.
Minden kérés tartalmaz verziót és képességeket a `_meta`mezőben; a HTTP-útválasztás a
`Mcp-Method` és a `Mcp-Name` mezőt használja, ha szükséges. Ezek a mezők nem megbízható metaadatok,
nem pedig személyazonosságot igazoló adatok. Soha ne adj jogosultságot kliensnév, kapcsolat-azonosító vagy megjegyzett
munkamenet alapján.

A [környezeti példa](../../../../05-AdvancedTopics/samples/advanced_server.py) kifejezett példát mutat
a szerver által kibocsátott, lejárattal, visszavonással és tulajdonos-ellenőrzéssel védett fogantyúkra. Az operációsrendszer-felhasználóhoz
kötés csak helyi stdio esetén megfelelő. Egy távoli szervernek a fogantyúkat az
érvényesített alanyhoz kell kötnie, és minden használatkor újra kell engedélyeznie azokat egy megosztott tároló alapján. A kitalálással
szembeni ellenállás önmagában nem jelent hozzáférés-vezérlést.

Az MRTR `requestState` a kliens által visszaadott értékként támadó által vezérelhető.
Az üzleti logikát befolyásoló állapotot integritás-, alany-, művelet-,
paraméter- és lejáratkötéssel védd. Egyszeri műveleteknél szerveroldali, egyszeri
felhasználást kikényszerítő ellenőrzést is alkalmazz. Az űrlapadatok bekérését ne tekintsd
a hitelesítés vagy a mellékhatással járó művelet jóváhagyása helyettesítőjének.

## Helyi átviteli réteg vezérlőelemei

A [HTTP-fixtúra-kiszolgáló](../../../../05-AdvancedTopics/samples/http_server.py) a következő címre kötődik: `127.0.0.1`
és explicit Host- és Origin-engedélylistákat alkalmaz. Csak aritmetikai műveleteket tesz lehetővé, és
nem **védett** éles végpont. A loopback- és Origin-ellenőrzések
mérséklik a DNS-újrakötés kockázatát, de nem helyettesítik a hitelesítést.

Használd az [OAuth-példát](../mcp-oauth2-demo/README.md) a védett helyi
gép-gép folyamathoz. A tesztjei valódi tokenkibocsátást, hibás erőforrás elutasítását, kibocsátó- és célközönség-ellenőrzéseket, valamint hivatalos SDK-eszközhívásokat tesztelnek.
Ez nem éles környezetre szánt engedélyezési kiszolgáló, és nem böngészős bejelentkezési megvalósítás.
Ez nem éles környezetre szánt engedélyezési kiszolgáló, és nem böngészős bejelentkezési megvalósítás.

## A modell és az eszközök biztonsága

A keresési kivonatokat, dokumentumokat, eszközkimeneteket és ügynökargumentumokat
nem megbízható adatként kezeld. Válaszd külön az utasításokat, őrizd meg az eredetet, engedélylistával
korlátozd az eszközöket és a célhelyeket, és érzékeny műveletekhez kérj kifejezett jóváhagyást.
Korlátozd a bemenet méretét, a kimenet méretét, a párhuzamosságot, a végrehajtási időt és a szolgáltatói költséget.
Folyamat-/és tároló-izolációt alkalmazz a végrehajtható számítási feladatokhoz; ne tegyél elérhetővé
korlátlan parancsértelmezőt vagy fájlírási eszközt kezdőknek szánt példaként.

A Microsoft Prompt Shields és az Azure AI Content Safety további észlelési
jelzéseket adhat; ezek nem bizonyítják, hogy a promptinjekcióval szemben védett vagy, illetve nem jelentenek hozzáférés-
vezérlési határt. Bekapcsolásuk előtt teszteld a téves pozitív és negatív találatokat, a leállásokat és az adatmegőrzési
követelményeket. Itt nem állítjuk, hogy élő Content Safety-integráció
van használatban.

## Felügyelet és ellátási lánc

A stdio-naplókat stderr-re írd, telepítésekhez pedig használd az OpenTelemetryt vagy a jóváhagyott telemetriai
folyamatodat. Takarítsd ki a tokeneket, a lekérdezési karakterláncban szereplő API-kulcsokat, a személyes
tartalmakat és a szolgáltató nyers kivételeit. Rögzítsd a műveletneveket, a biztonságos állapotkódokat,
az időtartamokat, a korrelációs azonosítókat és a szabályzati döntéseket. Korlátozd a
telemetria elérését, és tudatosan állítsd be a megőrzési időt.

Rögzítsd a függőségek verzióit, vizsgáld felül a upstream kiadásokat, futtass natív függőségvizsgálatot,
és tartsd meg a tesztelt zárolófájlokat, ha az ökoszisztéma használ ilyet. Egy sikeres egységteszt
nem bizonyítja a függőségvizsgálat lefedettségét. A bejelentett
biztonsági problémákat a tároló privát biztonsági folyamatán keresztül vizsgáld felül.

## Ellenőrzés és bizonyítékok

A `05-AdvancedTopics`könyvtárból futtasd a következőt:

```powershell
python -m pytest tests -q
```

Vizsgáld meg a célzott teszteket a rossz tulajdonosú/és lejárt fogantyúk, érvénytelen Host- és
Origin-értékek, protokollverzió-hibák, szolgáltatói hibák és a kifejezett Foundry-jóváhagyás ellenőrzéséhez.
A külön Java-mintához a dokumentációban leírtak szerint, annak könyvtárából futtasd a teszteket.
Ezek viselkedésellenőrzések, nem behatolási tesztek vagy biztonsági tanúsítások.
Ezek az ellenőrzések nem tesztelik az éles Entra-, külső OAuth-, Azure-telepítési vagy
biztonsági szolgáltatások hívásait; ezekhez konfigurált erőforrások és hitelesítő adatok szükségesek.

## Ellenőrzés és összefoglalás

Elég egy másik API-hoz kiadott OAuth-token az MCP-erőforrás meghívásához? Nem.
Érvényesítsd a token célközönségét és az egyes műveletekhez szükséges jogosultságokat.
A felderítési metaadatok és a kliens által megadott fogantyú nem bizonyítják a személyazonosságot.

## Mi következik?

**Előző:** [skálázás](../mcp-scaling/README.md) ·
**Következő:** [webes keresés](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->