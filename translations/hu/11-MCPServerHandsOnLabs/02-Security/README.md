# Biztonság és több-bérlős működés

Ez a lecke a következőket veszi alapul: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használj CPythont **3.13.17**, **mcp 2.3.0**, és opcionálisan az Inspectort **2.18.0**.
Olvasd el az aktuális [engedélyezési követelményeket](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
és [a biztonsági ajánlásokat](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
a [futtatható alkalmazással párhuzamosan](../solution/README.md).
A beállítás és a letöltések nélkül 45–90 percet szánj rá. Először olvasd el az
[architektúralabort](../01-Architecture/README.md) ; az élő izolációs
ellenőrzéshez a [04. labor](../04-Database/README.md).

## Tanulási célok

- Valósíts meg és ellenőrizz RLS-t a több-bérlős adatok izolálásához.
- Tervezd meg a Microsoft Entra ID-val történő hitelesítést és engedélyezést.
- Állíts be megfelelő adatvédelmet biztosító auditnaplózást.
- Alkalmazz többrétegű védelmet az alkalmazásban és az adatbázisban.
- Szisztematikus tesztekkel ellenőrizd a vezérlőket.
- Figyeld a biztonsági eseményeket, és határozz meg eljárást a kezelésükre.

## A bizalmi határ kijelölése

A szállított alkalmazás **kizárólag stdio-t használ**. A megbízható helyi üzemeltető adja meg a következőket:
`DATABASE_URL` és `ALLOWED_STORES`. Az eszközargumentumok, az elicitation-válaszok,
az ügyfél metaadatai és a lekért termékszövegek nem megbízhatók. Ezek egyike sem bővítheti az üzletazonosítók engedélyezési listáját
a megbízottnál. Minden helyi biztonsági határhoz külön folyamatot és korlátozott adatbázis-hitelesítő adatot használj
.

`Principal.authorize` minden eszközművelet előtt lefut, még az adatbázis/szolgáltatójának
elérése előtt. Az MRTR csak a hiányzó üzletválasztást kéri be; hozzáférést nem ad.
A hívó tetszőleges elicitation-választ küldhet, ezért a kiválasztás után
az engedélyezés ismét lefut. Korábbi eszközhívás, felderítési válasz, kapcsolat
vagy átlátszatlan folytatási állapot nem bizonyítja a személyazonosságot.

## Adatbázis-vezérlők rétegzése

Nézd át a [schema.sql fájlt](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) és
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Használj olyan futásidejű bejelentkezést, amely nem tulajdonos és nem superuser, és amely örökli a `mcp_reader`,
   nem rendelkezik `BYPASSRLS`jogosultsággal, továbbá nincs írási vagy séma-létrehozási jogosultsága.
1. Engedélyezd és kényszerítsd ki az RLS-t minden bérlőhöz tartozó táblán, beleértve a beágyazásokat
   és a tételeket is. Az összetett idegen kulcsok tartalmazzák a bérlő kulcsát.
1. Használj SELECT-szabályzatokat, amelyek megtagadják a hozzáférést, ha hiányzik az/üres üzletbeállítás.
1. Nyiss írásvédett tranzakciót, mielőtt a környezetet beállítod a következővel:
   `set_config('app.store_id', $1, true)`.
1. Minden lekérdezési értéket paraméterként adj át. Elnevezett műveleteket tegyél elérhetővé, ne hívó által megadott SQL-t vagy tetszőleges
   tábla-/oszlopazonosítókat.
1. Korlátozd a dátumtartományt, az eredmények számát, a készlet méretét és a végrehajtási időt.

Az egyéni PostgreSQL-beállítás **nem hitelesítési mechanizmus**. Az adatbázis-bejelentkezés bármely birtokosa
képes lehet beállítani. Az alkalmazásnak bizalmasan kell kezelnie az adatbázis-hitelesítő adatot, el kell utasítania a jogosulatlan üzleteket, és nem tehet elérhetővé tetszőleges
SQL-útvonalat. A feltört alkalmazásokkal szembeni erősebb védelemhez használj
különálló bérlői hitelesítő adatokat,
adatbázisokat vagy az adatbázis által kikényszerített identitás-hozzárendelést/.

`FORCE ROW LEVEL SECURITY` nem korlátozza a superuser-fiókokat vagy a `BYPASSRLS` szerepköröket.
A kiépítés és az adatbetöltés külön üzemeltetői jogosultságot használ. Soha ne tedd ezeket a
hitelesítő adatokat az MCP-gazdagép konfigurációjába. A példa csak szintetikus ügyfélneveket olvas; a személyazonosításra alkalmas adatok hozzáadása előtt felül kell vizsgálni az adatok besorolását és megőrzési idejét.
Az

## Távoli HTTP-engedélyezési határ megtervezése

A helyi megbízott önmagában nem elegendő az Azure Container Apps vagy egy megosztott HTTP-kiszolgáló esetén. Az OAuth tokenekkel delegálja a hozzáférést; egy
kibocsátó **hozza létre a tokent, és annak** a
célközönsége **azonosítja a tervezett címzettet. A Proof Key for Code** Exchange
(PKCE) (az engedélyezési kódot ahhoz az ügyfélhez köti, amelyik kérte.) A
webhelyek közötti kéréshamisítás ((CSRF)) arra veszi rá a böngészőt, hogy nem kívánt kérést küldjön; a
szerveroldali kéréshamisítás ((SSRF)) pedig arra, hogy a kiszolgáló nem kívánt célhelyről kérjen le adatokat. A DNS-újrakötés megváltoztatja a névfeloldás eredményeit, és így nem kívánt címre irányítja át a
kérést. A Transport Layer Security
(TLS) (védi a) hálózati forgalmat. A végpont elérhetővé tétele előtt hajtsd végre az alábbi vezérlőket:
Hálózati forgalmat. A végpont elérhetővé tétele előtt hajtsd végre az alábbi vezérlőket:

| Terület | Elvárt kialakítás |
| --- | --- |
| Védett erőforrások felderítése | Tegyél közzé RFC 9728 szerinti metaadatokat és egy hasznos `WWW-Authenticate` kihívást; az ügyfelek az RFC 8414 vagy az OpenID Connect felderítésén keresztül találják meg a megbízható engedélyezési kiszolgáló metaadatait. |
| Engedélyezési kód folyamat | Használj OAuth 2.1-et, S256-tal működő PKCE-t, pontos átirányítási URI-egyezést, CSRF-védelmet és egyszer használatos, rövid élettartamú állapotot. |
| Erőforrás-azonosítók | Add meg az RFC 8707 szerinti `resource` értéket mind az engedélyezési, mind a tokenkérésekben, a kanonikus MCP-kiszolgáló URI-ját azonosítva. |
| Token ellenőrzése | Minden kérésnél ellenőrizd az aláírást, az/algoritmust, a megbízható kibocsátót, az MCP-kiszolgáló célközönségét, a lejáratot/és az érvényesség kezdetét, valamint a műveletspecifikus hatóköröket; az ellenőrzött identitást szerveroldalon rendeld hozzá az üzletekhez. |
| A kibocsátó válaszának ellenőrzése | Rögzítsd a PKCE-kéréshez az ellenőrzött, elvárt kibocsátót. Hasonlíts össze minden megadott `iss` értéket pontosan, a hibaválaszokban is, mielőtt kódot küldenél egy tokenvégpontra. Utasítsd el a hiányzó `iss` értéket, ha a metaadatok meghirdetik; `authorization_response_iss_parameter_supported=true`ha nincs meghirdetve, és hiányzik is, a specifikáció szerint folytatni lehet. Ne normalizáld a kibocsátó karakterláncát. |
| Ügyfélregisztráció | Részesítsd előnyben a Client ID Metadata Documents használatát ((CIMD)) vagy az előzetes regisztrációt, ha támogatott. A dinamikus ügyfélregisztráció elavult, nem ez az új példa alapértelmezése. A lekért metaadatokat kezeld nem megbízhatóként, és védekezz az SSRF és a DNS-újrakötés ellen. |
| Továbbfelé használt hitelesítő adatok | Soha ne add tovább az ügyfél MCP-hozzáférési tokenjét a PostgreSQL-nek vagy a Foundrynak. Szerezz be külön, megfelelő hatókörű továbbfelé használt tokent/vagy hitelesítő adatot. |
| Hálózati határ | Használj TLS-t, ellenőrizd a Host és az Origin értékét kifejezett engedélyezési listák alapján, utasítsd el az érvénytelen origin értékeket, védd a DNS-feloldást, a helyi figyelőket pedig csak a loopback címhez rendeld. A hiányzó Origin nem jelent hitelesítést. |
| Hozzájárulás és hatókör | Csak a legkisebb jogosultságot igényeld, és csak az aktuális művelethez emeld a jogosultságot. A proxyhoz szükséges a felhasználó ügyfelenkénti hozzájárulása, mielőtt harmadik félhez irányuló engedélyezést végezne. |

Használd az SDK aktuális, állapot nélküli Streamable HTTP-támogatását és az aktuális protokollt használó
ügyfeleket. A nyers HTTP-kérésekhez egyező útválasztási fejlécek szükségesek (`Mcp-Method`,
és `Mcp-Name` elnevezett műveletekhez)verziómetaadatok, valamint Authorization fejléc
minden kérésnél. Ne vezess vissza kézfogást, munkamenet-azonosítót, régi SSE-végpontot
vagy állandó `logging/setLevel` beállítást.

Ez a lecke a távoli határt ismerteti; az alkalmazás nem tartalmaz token
ellenőrzőt vagy felhővégpontot. Teszteld az engedélyezési kiszolgáló, az átjáró és az Entra
együttműködését tényleges üzembe helyezésben, negatív tesztekkel együtt.

## Naplózás és ellenőrzés

Őrizd meg az üzemeltetői audit eseményeit az engedélyezés megtagadásáról, az eszközművelet eredményéről, időtartamáról
és egy nem érzékeny korrelációs azonosítóról. Korlátozd a hozzáférést és a megőrzési időt.
Ne naplózz bearer tokeneket, kapcsolati karakterláncokat, teljes argumentumokat, termékbeágyazásokat vagy ügyféladatokat. A naplóüzenet a vizsgálat bizonyítéka,
nem pedig annak bizonyítéka, hogy a PostgreSQL megtagadta a hozzáférést.
Futtasd le az

offline teszteket [a megtagadott üzletekre és az MRTR megszakítására. Futtasd le az](../solution/README.md#run-without-external-services)
élő adatbázistesztet
[a tényleges RLS, a készlet újrafelhasználása, a visszagörgetés és az írásvédett jogosultságok ellenőrzéséhez. A mockok csak az alkalmazás szerződését tesztelik; az SQL-elemző tesztek csak a szintaxist.](../solution/README.md#verify-real-postgresql-isolation)
Tényleges RLS-t, készlet-újrafelhasználást, visszagörgetést és írásvédett jogosultságokat ellenőriz. A mockok csak az alkalmazás szerződését tesztelik; az SQL-elemző tesztek csak a szintaxist.
Teszteld a

## Készíts fenyegetési táblázatot, amelyben szerepel egy nem megbízható eszközhívó, egy feltört gazdagép, egy rosszindulatú

termékleírás, kiszivárgott adatbázis-hitelesítő adat és tévesen kiosztott üzemeltetői szerepkör.
Mindegyiknél azonosítsd a megelőzést, az észlelést, a fennmaradó kockázatot és a felelőst.
Távoli engedélyezés esetén készíts negatív tesztterveket a hibás célközönségre, a lejárt

tokenre, a hibás kibocsátóra, a megadott, de eltérő
értékre, a meghirdetett, de hiányzó `iss`értékre, a nem megbízható Originre, a visszavont üzlet-hozzáférésre és a bérlők közötti fogantyú-újrafelhasználásra. Rögzítsd `iss`,
az elvárt HTTP-
protokollhibát, és erősítsd meg, hogy nem történt továbbfelé irányuló hívás./Ellenőrizd a fenyegetési táblázatot: a futásidejű adatbázis-hitelesítő adat kiszivárgása fennmaradó

kockázat, mert önmagában egy adatbázis-beállítás nem hitelesíti az üzletet. Egy megtagadott
eszközhívás nem érheti el az adattárat vagy a szolgáltatót.
Incidens esetén korlátozd a hozzáférést, őrizd meg a megtisztított bizonyítékokat, vond vissza az érintett

hitelesítő adatokat és
fogantyúkat a jóváhagyott eljárás szerint, ellenőrizd a bérlői határokat,/és kövesd az adattár
biztonsági szabályzatát [. Ne tegyél közzé](../../SECURITY.md)nyilvánosan még nem ismert sérülékenységi részleteket.
A tanultak összefoglalása

## A hitelesítés megállapítja, ki hívja a rendszert; az engedélyezés korlátozza a műveleteket;

az RLS pedig további adatbázis-vezérlést biztosít.
Előző: architektúra
[Következő: környezet beállítása](../01-Architecture/README.md) |
[Következő: környezet beállítása](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->