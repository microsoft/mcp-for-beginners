# Bevált módszerek és optimalizálás

A lecke célja az [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a CPython **3.13.17**, **mcp 2.3.0**, és az opcionális Inspectort **2.18.0**.
Fejezze be a [közös megoldást](../solution/README.md) a záróprojekt előtt.
A beállítás és az erőforrások előkészítésének idejét nem számítva 45–90 percet szánjon rá. Tekintse át az előző
laborokat. Az élő adat-visszakeresési, adatbázis-, csomagolási és felhőfeladatokhoz
az ezekhez tartozó opcionális függőségekre van szükség.

## Tanulási célok

- Alkalmazzon méréseken alapuló teljesítményoptimalizálásokat.
- Erősítse meg az alkalmazás, az identitás, a hálózat és az adatbázis határait.
- Tervezzen skálázható telepítési mintákat.
- Alakítson ki felügyeleti, karbantartási és helyreállítási eljárásokat.
- Tartsa kézben a költségeket a hibák elfedése nélkül.
- Járuljon hozzá reprodukálható fejlesztésekkel az MCP-közösséghez.

## Optimalizálás bizonyítékok alapján

A finomhangolás során őrizze meg az elnevezett lekérdezések és a tenantok határait. Kezdje a
lekérdezési tervekkel, a pool várakozási idejével és a szolgáltató késleltetésével egy ismert adathalmazon. Őrizze meg a pontos
eredményeket és a tenantok elkülönítését, amikor egy index, gyorsítótár vagy rangsorolási módosítás hatását hasonlítja össze.

Ne tiltsd le globálisan a szekvenciális beolvasásokat, és ne állíts be emelt jogosultságú szerverbeállításokat
a szokásos pool-kapcsolatfelvételeknél, illetve ne növeld a pool korlátait kizárólag a CPU-k száma alapján. Számolj
minden replikával, adatbetöltési folyamattal, karbantartási feladattal és downstream kvótával.
Az időtúllépéseknek és a megszakításoknak vissza kell görgetniük a tranzakciót, és fel kell szabadítaniuk a kapcsolatokat.

A gyorsítótárazás új adathatárt hoz létre. Az eredményeket bérlő, jogosultság szempontjából releváns
identitás/szabályzatverzió, lekérdezési argumentumok és modell/korpuszverzió szerint, ahol ez alkalmazható.
Korlátozza a gyorsítótár méretét és élettartamát. A visszavonásokhoz és az adatok frissítéséhez érvénytelenítés szükséges.
Az oktatóalkalmazás szándékosan nem használ folyamatglobális eredmény/beágyazási gyorsítótárat,
így semmilyen rejtett gyorsítótár nem szivárogtathatja át az egyik adattár eredményeit egy másikba.

## Őrizd meg a biztonsági modellt

Tekintsd át a [biztonsági labort](../02-Security/README.md) mielőtt bármilyen hálózati
végpontot. Az éles környezetre vonatkozó ellenőrzőlista tartalmazza az aktuális OAuth-metaadatokat/PKCE/erőforrás
jelzőket, pontos issuer-válasz-ellenőrzést, audience-ellenőrzéseket, nincs token
átengedés, Host/Origin/DNS-védelmet, a legkisebb jogosultság elvét, paraméterezett SQL-lekérdezéseket,
tenantbiztos kulcsokat és valódi negatív RLS-teszteket.

Egyetlen modell/eszközargumentum sem biztosít hozzáférést az adattárhoz. A folytatási token legyen
kifejezett, a hívóhoz kötött, korlátozott hatókörű, lejáró és visszavonható, az engedélyezést
minden használatkor újra ellenőrizni kell. Soha ne alakítsd a requestState-et, a discoveryt, egy adatbázis-beállítást,
vagy egy tartós kapcsolatot személyazonosság-hitelesítő adattá.

Tartsd külön a futtatási, adatbetöltési, migrációs, biztonsági mentési és telepítési identitásokat.
Az engedélyezett üzemeltetői munkafolyamat szerint cseréld le a hitelesítő adatokat, és ellenőrizd, hogy a régi
hitelesítőadat-/fogantyúk már nem működnek. Ne cserélj le valódi hitelesítő adatokat, és ne gyengítsd
a biztonsági beállításokat egy oktatóanyag alapértelmezett tesztparancsának részeként.

## Tervezzen megbízható üzemeltetést

Promótáld a megváltoztathatatlan artefaktumokat a forrásrevíziójukkal, a függőségfeloldással,
a végrehajtott tesztek bizonyítékaival és az ismert hiányosságokkal együtt. Az SDK-frissítések után ellenőrizd újra a protokoll viselkedését: a felderítést, a kötelező eredménytípusokat, a verzióhibákat, az MRTR-t és a kérés
metaadatai megfigyelhető viselkedésnek számítanak, nem pedig egy csomagverzió kipipálandó jelölőnégyzetének.
metaadatai megfigyelhető viselkedésnek számítanak, nem pedig egy csomagverzió kipipálandó jelölőnégyzetének.

Tarts fenn tesztelt biztonsági mentési/helyreállítási eljárásrendet, feladatátvételi tervet, visszaállítási artefaktumot,
ügyeletes felelőst, megőrzési szabályzatot és korlátozott újrapróbálkozási szabályzatot. Különíts el keretet a naplók,
adatbázis-tárhely/indexek, beágyazások, hálózat és üresjárati kapacitás költségeire. A szolgáltató
hibája nem jogosít fel arra, hogy kitalált beágyazásokat adj vissza, vagy üresnek és
sikeresnek állíts be egy eredményt.

A felhőalapú telepítés, a gazdagépek közötti együttműködés és a szolgáltatási szintű célkitűzések megkövetelik
az ellenőrzéseket a megfelelő környezetben.

## Záróprojekt értékelése

| Feladat | Elfogadási bizonyíték |
| --- | --- |
| Indítsd el a hivatalos klienst | Aktuális felderítés, valamint strukturált jelentés a várt seed-mennyiségekkel |
| Az MRTR bemutatása | Kérdéskör adatbázis-művelet nélkül; elfogadási és megszakítási kimenetelek |
| Utasíts el egy jogosulatlan tárolót | Nincs adattár/szolgáltatóhívás és egyértelmű hiba |
| Ellenőrizd az SQL-paraméterkötés/kontextusát | Offline szerződéstesztek, valamint valódi, egykapcsolatos poolon végzett RLS-teszt |
| Hasonlítsd össze a visszakeresést | Engedélyezett szemantikus/hibrid találatok és valós embeddingekkel mért relevanciahalmaz |
| Hangolj egy lekérdezést | Előtte/utáni tervek, azonos helyesség, valósághű késleltetési adatok |
| Csomagold az alkalmazást | Átvizsgált konténerkép-tartalom, nem rootként futó környezet, beágyazott hitelesítő adatok nélkül |
| Tervezd meg a távoli telepítést | Tesztelt token/Origin/bérlőhatár az ingressnek való kitettség előtt |
| Gyakorold az üzemeltetést | Visszaállítási eredmény, visszagörgetési feltételek, riasztásért felelős személy és maszkolt telemetria |

Végezzen el minden alkalmazandó ellenőrzést, mielőtt a záróprojektet késznek tekintené.
Az offline tesztcsomag önmagában nem igazolja az éles adatbázis/felhőbeli működését
vagy az éles környezetre való felkészültséget.

## Felelősségteljes hozzájárulás

A módosítások beküldésekor adj meg minimális reprodukciót, az aktuális SDK/specifikációjának revízióját, egyértelmű
tesztparancsokat és minden minta forrását. Kövesd az adattár
[hozzájárulási útmutatóját](../../CONTRIBUTING.md) és
[biztonsági szabályzatát](../../SECURITY.md) a megfelelő bejelentési csatorna kiválasztásához.

A további munkához adjon hozzá egy jól körülhatárolt üzleti jelentést, vagy értékeljen egy másik
visszakeresési stratégiát. Ne bővítse a szervert tetszőleges SQL-lel csak azért, hogy
rugalmasabbá tegye a demót.

## Amit megtanultál

Az átfogó útvonal ötvözi a jelenlegi MCP-mechanikákat, a kifejezett jogosultságot és egy koherens
adatbázismodellt, valódi lekérdezési adaptereket és bizonyítékokon alapuló műveleteket.
[Előző: monitorozás](../11-Monitoring/README.md) |
[Következő: 12. modul](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->