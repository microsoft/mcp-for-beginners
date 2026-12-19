# Alapvető architektúrafogalmak

Ez a lecke a következőkre készült: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a CPython **3.13.17**, **mcp 2.3.0**, és az opcionális Inspectort. **2.18.0**.
Ez az architektúráról szóló lecke a [megosztott alkalmazáshoz készült,](../solution/README.md),
nem pedig egy második, önálló kiszolgálóhoz.
A beállítást és a letöltéseket nem számítva 45–90 percet szánjon rá. Először olvassa el a
[bevezetőt](../00-Introduction/README.md) ; ezt követi az offline gyakorlat
amelyhez a [megoldás beállítása](../solution/README.md#run-without-external-services).

## Tanulási célok

- Elemezze a protokoll-, üzleti, adat- és infrastruktúrarétegeket.
- Magyarázza el az egyes összetevők felelősségét.
- Tervezzen több-bérlős relációs sémát.
- Valósítsa meg a kapcsolatpoolozást és az erőforrások élettartamának kezelését.
- Alkalmazzon hibakezelési és naplózási mintákat.
- Értékelje az architekturális kompromisszumokat.

## Kövesse a függőségi gráfot

| Fájl | Felelősség | Ezt olvassa el |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, eszközök, a principal ellenőrzései, MRTR | Kéréshatárok |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Beállítások, repository- és embedder-protokollok, valódi adapterek | Erőforrások élettartama és SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Kereskedelmi táblák, kulcsok, RLS és indexek | Adatintegritás |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Hivatalos kliens, explicit felderítés és hívások | A protokoll adatfolyama a gazdagép oldalán |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Kizárólag az üzemeltető által végzett embedding-betöltés | Az olvasási és írási jogosultságok szétválasztása |

`create_server(repository, embedder, principal)` a hivatalos SDK-t kombinálja
injektált külső függőségekkel. Éles környezetben valódi adapterek jönnek létre a
`dependencies`; a tesztcsomagban pedig tesztduplumok. Nincs olyan éles
környezeti változó, amely letiltaná a biztonságot vagy hamis adatokra cserélné az adatbázist.

Az éles környezet életciklus-kezelője egyszer nyit meg egy poolt és egy HTTP-klienst, majd leállításkor
bezárja őket. Minden adatbázis-művelet saját kapcsolatot és tranzakciót használ.
Soha ne tároljon egy folyamat egészére érvényes „aktuális felhasználó” objektumban kölcsönzött kapcsolatot, boltkiválasztást vagy
bearer tokent.

## Válassza külön a transzport élettartamát a jogosultságoktól

Az MCP 2026-07-28 kérései önállóak. Egy HTTP-kapcsolat vagy stdio-cső újrahasználata
nem hitelesít egy új műveletet. A helyi folyamat principalját
a megbízható üzemeltető rögzíti, míg minden eszközhívás megadja a bolt és a
lekérdezés paramétereit.

Távoli, többfelhasználós működés esetén származtasson principalt egy
**minden HTTP-kérésnél**, ellenőrzött tokenből, majd használja ezt a kéréshez kötött principalt ugyanazon
szolgáltatási határon belül. Ne tegye `ALLOWED_STORES` kliens által vezéreltté, és ne használjon továbbított fejlécet
azonosítóként, hacsak nincs védett, hitelesített átjáróra vonatkozó szerződés.

Ezekhez a korlátozott lekérdezésekhez nincs szükség a hívásokon átívelő alkalmazásszintű fogantyúra. Ha
lapozást vagy jelentésfeladatot ad hozzá, a fogantyút tegye explicitté, átláthatatlanná, rövid élettartamúvá,
visszavonhatóvá, és kösse a hitelesített hívóhoz, bérlőhöz, művelethez és
normalizált argumentumokhoz. Minden keresésnél végezze el újra az engedélyezést. A fogantyú nem bearer
hitelesítő adat, és nem jogosít fel a bolt megváltoztatására.

## Tervezze meg az adatbázisréteget

Minden, bérlőhöz tartozó tábla tartalmazza a következőt: `store_id`. Az összetett idegen kulcsok megakadályozzák, hogy
az egyik bolt tételsora egy másik bolt termékére vagy értékesítésére mutasson.
A lekérdezésekben szerepeljen explicit boltfeltétel, **és** használja az RLS-t többrétegű védelemként.

`PostgresRepository.connection` megnyitja `transaction(readonly=True)` és hívja
`set_config('app.store_id', $1, true)`. Az utolsó `true` a kontextust
tranzakcióhoz köti. A véglegesítésnek, visszagörgetésnek és megszakításnak egyaránt fel kell szabadítania a
kapcsolatot úgy, hogy a következő hívó ne örökölje az előző boltot.

A futtatókörnyezet szerepköre nem táblatulajdonos, szuperfelhasználó vagy `BYPASSRLS` szerepkör. Csak
SELECT-jogosultságai vannak. A pool legfeljebb öt egyidejű kapcsolatot engedélyez, és
tíz másodperces parancs-/utasítás-időtúllépést érvényesít. Ezek példaként megadott korlátok,
nem általános méretezési ajánlások.

## Válasszon hasznos hibákat és telemetriát

A várható bemeneti, engedélyezési és függőségi hibák eszközhibává válnak,
nem pedig üres, sikeres jelentéssé. Az adatbázis-/szolgáltató részletei kizárólag az üzemeltetői diagnosztikában, megtisztított hibakategóriákként jelenjenek meg. Az eszköznevek és a művelet időtartama
biztonságos üzemeltetési címkék; a nyers promptok, SQL-értékek, tokenek és ügyfélsorok
nem azok.
—

A jelentéskészítő eszköz megtisztított sorszámot ír a Pythonon keresztül a stderr kimenetre, a
`logging` modul használatával. Nem küld MCP-naplóértesítéseket: a protokollszintű naplózás
(`logging/setLevel`, `notifications/message`) a 2026-07-28-as verzióban elavult, ezért
a példa nem támaszkodik az SDK elavult naplózási segédprogramjára. Az a kérés, amely
megadja a `io.modelcontextprotocol/logLevel` metaadatkulcsot, továbbra sem kap
protokollszintű naplóértesítést. Az üzemeltetői naplók a stderr kimenetre kerülnek, így a stdout továbbra is MCP
JSON-RPC marad.

## Gyakorlat

Futtassa le [az offline tesztcsomagot](../solution/README.md#run-without-external-services).
Kövesse végig egy sikeres jelentés és egy adatbázishiba útját a forráskódon és a
teszteken keresztül. Ezután rajzolja fel a saját réteghatárát egy távoli, tokennel hitelesített
principal számára úgy, hogy közben nem változtatja meg a repository felületét.

Hasonlítsa össze a megosztott sémát használó RLS-megoldást a bérlőnként külön adatbázist használó megoldással. Térjen ki a
kapcsolatok számára, a migrációkra, a biztonsági mentések helyreállítására, az üzemeltetői hibákra és a
hatókörre. Magyarázza el, miért ronthatja a teljesítményt az indexvizsgálatok erőltetése vagy a pool mérések nélküli
növelése.

Ellenőrizze a válaszát: a tranzakcióhoz kötött bolti beállítás a tranzakcióval együtt megszűnik,
miközben a pool újra felhasználhatja a kapcsolatot. A bérlőnként külön adatbázis
másfajta elszigetelési határt biztosít, de többletmunkát jelent a kiépítés és a migrációk során.

## A tanultak

Ossza meg az infrastruktúrát, ne a felhasználói jogosultságokat közvetve.
[Előző: bevezetés](../00-Introduction/README.md) |
[Következő: biztonság és több-bérlős működés](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->