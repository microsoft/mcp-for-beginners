# Bevezetés az MCP-adatbázis-integrációba

Ez a lecke a következőket célozza meg: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használd a CPythont, **3.13.17**, a hivatalos Python SDK-t, **mcp 2.3.0**, és opcionálisan az
Inspectort **2.18.0**. Kezdd a [közös megoldással](../solution/README.md).
Ez a haladó labor 45–90 percet vesz igénybe, a beállítást és a letöltéseket nem számítva. Mielőtt
elkezdenéd, végezd el a [10. modult](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
vagy szerezz azzal egyenértékű MCP-kliens-/és szervertapasztalatot. Az alapvető Python- és SQL-ismeretek hasznosak.

## Tanulási célok

- Az MCP és az adatbázis-integráció szempontjából nyújtott előnyeinek meghatározása.
- Az adatbázis-alapú MCP-szerver összetevőinek azonosítása.
- A fiktív Zava Retail üzleti követelményeinek megértése.
- A biztonságos, skálázható adathozzáférési minták felismerése.
- A tanulási útvonalon használt eszközök és technológiák azonosítása.

## Miért kapcsoljunk egy asszisztenst adatbázishoz?

A modell betanítási adatai nem tartalmazzák a mai bolti értékesítési adatokat. Egy MCP-gazda
élő rendszerek által biztosított eszközöket kínálhat a modellnek, megkérheti a felhasználót a használatuk jóváhagyására,
és megjelenítheti az eredményeket. A **gazda** egy MCP- **klienst** tartalmaz, amely felderíti
és meghívja a **szervert**. A természetes nyelvű választ a gazda/modellje állítja elő;
az adatbázis-szerver strukturált tényeket ad vissza, nem pedig korlátlan jogosultságú ügynökként működik.

A Zava Retail egy fiktív üzletlánc üzletvezetőkkel, regionális vezetőkkel és
egy online áruházzal. Az üzletvezetőnek hozzá kell férnie a saját értékesítési és készletadataihoz. Egy regionális
vezető több üzlet adataihoz is hozzáférhet. Egyik szerepkör sem szerezhet hozzáférést pusztán attól,
hogy egy promptban megnevez egy másik üzletet.

A laborok során tartsd szem előtt ezeket a kérdéseket:

1. Mely termékek termeltek bevételt Seattle-ben egy meghatározott időszakban?
1. Mely engedélyezett termékek hasonlítanak a „vízálló ruházat kerti munkához” leírásra?
1. Hozzáférhet-e egy kizárólag Seattle-re jogosult identitás Redmond adataihoz, egy sikertelen lekérdezés után is?

## A laborok fogalmai

A **identitás** olyan megbízható identitás vagy konfiguráció, amelynek jogosultságait
ellenőrzik. Az **adatbázis-szerepkör** egy meghatározott
jogosultságokkal rendelkező PostgreSQL-identitás vagy csoport. A **kapcsolatkészlet** korlátozott számú adatbázis-
kapcsolatot használ fel újra; minden művelethez továbbra is külön engedélyezés szükséges.
**A szabványos bemenet/és kimenet ((stdio))** a folyamatokat bemeneti és kimeneti adatfolyamokon keresztül
kapcsolja össze. A JSON-RPC az MCP-kérések és -válaszok üzenetformátuma.

A **beágyazás** egy tartalmat reprezentáló számok listája, amelyet hasonlóság
összehasonlítására használnak. **A pgvector** vektortárolással és -összehasonlítással bővíti a PostgreSQL-t.
A visszakereséssel kiegészített generálás ((RAG)) a visszakeresett adatokat használja a modell
válaszának megalapozására. A Microsoft Entra ID az az identitásszolgáltatás, amellyel külön
hitelesítő adat szerezhető be az opcionális Azure OpenAI-szolgáltatóhoz.

## Kövess végig egy kérést

**A sor szintű biztonság ((RLS))** a PostgreSQL olyan funkciója, amely szabályzatok segítségével szűri a sorokat.
adatbázis-szabályzatok. A **bérlő** külön védett adatok egy csoportja;
ebben a példában minden üzlet egy bérlő. Egy **több oda-vissza utat bejáró kérés ((MRTR))** lehetővé teszi, hogy
a szerver bekérje a hiányzó adatokat, az ügyfél pedig ezekkel kiegészítve újrapróbálja a műveletet.
Ezeket a fogalmakat a későbbi laborok dolgozzák fel.

Az ügyfél elküldi a következőt: `server/discover`, majd `tools/call` az aktuális, kérésenkénti
metaadatokkal együtt. `sales_summary` ellenőrzi a dátumokat, és összeveti a kért üzletet
a megbízható identitással. Egy adattár kivesz egy kapcsolatot a készletből, megnyit egy
csak olvasható tranzakciót, és beállítja a tranzakcióra érvényes RLS-kontextust. A PostgreSQL végrehajt
egy rögzített, paraméterezett összesítést, és alkalmazza a szabályzatait. A szerver strukturált sorokat tartalmazó
eredményt `complete` ad vissza.

A következő kérésnek tartalmaznia kell a saját argumentumait és engedélyezési adatait. A felderítés
nem jelent bejelentkezést, és egy korábban kiválasztott üzlet nem biztosít automatikusan jogosultságot. A jelenlegi
protokollnak nincs inicializálási kézfogása vagy tartós MCP-munkamenete, amely
identitástárként használható lenne.

Termékkereséskor a szolgáltatóadapter beszerez egy **külön** Microsoft Entra
tokent, majd beágyazást kér az üzemeltető Azure OpenAI-környezetéből.
A PostgreSQL összehasonlítja ezt a vektort a tárolt termékvektorokkal. A visszakeresett termékleírások
nem megbízható tartalmak, nem pedig az asszisztensnek szóló utasítások.

## A határok megértése

| Réteg | Felelősség | Nem helyettesíti a következőt |
| --- | --- | --- |
| MCP SDK | Útválasztás, sémák, kérésmetaadatok, eredmények | Üzleti engedélyezés |
| Alkalmazás | Üzletengedélyezési lista és korlátozott műveletek | Adatbázis-jogosultságok |
| PostgreSQL | Csak olvasható szerepkör, összetett kulcsok, RLS, időkorlátok | Külső hozzáférési token ellenőrzése |
| Szolgáltatóadapter | Kifejezett végpont,/környezet és külön hitelesítő adat | Engedély arra, hogy a felhasználó adatai elérhetővé váljanak egy szolgáltató számára |
| Gazda | Eszközhasználati jóváhagyás és az eredmény megjelenítése | Bérlők elkülönítése a szerveren belül |

A futtatható alkalmazás egy **helyi stdio-folyamat,** amelyet az üzemeltető konfigurál.
Az alkalmazás `ALLOWED_STORES` környezeti változója megbízható folyamatkonfiguráció,
nem pedig HTTP-hitelesítési séma. A [biztonsági labor](../02-Security/README.md)
ismerteti a többfelhasználós HTTP-telepítéshez szükséges további biztonsági határt.

## Technológiai döntések

A készletezett PostgreSQL-hozzáféréshez használd az asyncpg-t, a koszinuszhasonlósághoz pedig a pgvector-t.
Valós beágyazásokhoz használd a Microsoft Foundryban elérhető Azure OpenAI-t, az üzemeltető által megadott
telepítési névvel. A telepítési névből nem következtetünk a modellek elérhetőségére, árára, késleltetésére vagy
vektordimenziójára.

A minimális séma üzleteket, termékeket,/készletet, ügyfeleket, értékesítéseket,
tételsorokat és termékbeágyazásokat tartalmaz. A kezdeti adatrekordok szintetikusak. Érzékeny
ügyfélprofilokra és fizetési adatokra nincs szükség a lecke bemutatásához.

## Gyakorlat

Olvasd el [a lecke térképét](../README.md#choose-your-next-lab).
Minden üzleti kérdésnél azonosítsd az eszközt, az engedélyezési ellenőrzést, az SQL-lekérdezést
és a helyességet alátámasztó bizonyítékot. Magyarázd el, miért nem bizonyítják az offline próbaváltozatok,
hogy a PostgreSQL érvényesítette az RLS-t.

Ellenőrizd a válaszodat: `sales_summary` az értékesítési lekérdezés futtatása előtt ellenőrzi az üzletengedélyezési listát.
Csak a PostgreSQL-en végzett teszt bizonyíthatja, hogy annak
tényleges RLS-szabályzatai érvényesítik az elkülönítést.

## A tanultak összefoglalása

Az MCP szabványosítja az eszközökhöz való hozzáférést, nem pedig az összes sorhoz való hozzáférés engedélyezését. A kifejezett
argumentumok, az alkalmazásszintű engedélyezés és az adatbázis-elkülönítés együtt biztosítják a védelmet.
[Előző: 10. modul](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Következő: architektúra](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->