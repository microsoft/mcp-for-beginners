# Üzembe helyezési stratégiák

Ez a lecke erre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használj CPython **3.13.17**, **mcp 2.3.0**, és opcionálisan Inspector **2.18.0**.
Ez a szakasz csomagolja a [közös helyi alkalmazást](../solution/README.md), majd
külön elfogadási feladatot határoz meg a távoli üzembe helyezéshez.
A feladatra 45–90 percet szánj, a beállítás és az erőforrások létrehozása nélkül. Először olvasd el a
[tesztelésről szóló részt](../08-Testing/README.md) . Az opcionális lemezkép összeállításához
Docker szükséges; a tényleges adatbázis-hozzáféréshez a 04-es laborgyakorlat kell. A távoli üzembe helyezés tervezési
feladat, amely további megvalósítást és jóváhagyott Azure-erőforrásokat igényel.

## Tanulási célok

- A szerver csomagolása többlépcsős konténerépítéssel.
- Azure Container Apps-üzembe helyezés tervezése biztonságos hálózatkezeléssel.
- A PostgreSQL rendelkezésre állásának és helyreállításának konfigurálása.
- Üzembehelyezési folyamatok és továbbítási ellenőrzési pontok tervezése.
- Skálázás mért erőforráskorlátok alapján.
- Az üzembe helyezések monitorozása és a visszaállítás gyakorlása.

## Az stdio alkalmazás csomagolása

Olvasd el a [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) és a
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore)fájlt. A build CPython 3.13.17-et használ,
rögzített verziójú közvetlen függőségeket telepít egy buildfázisbeli virtuális környezetbe,
és csak a futtatáshoz szükséges forráskódot másolja át a nem root felhasználóval futó végső lemezképbe. Kihagyja a `.env`,
tesztfájlokat, a gyorsítótárakat és a helyi virtuális környezetet.

A következő könyvtárból: `solution`, egy olyan gépen, amelyre úgy döntöttél, hogy telepíted a Dockert:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

A második parancs egy stdio-folyamat, amely MCP-kliensre vár. Nem
nyit meg portot, és nem hoz létre HTTP-szolgáltatást. Egy kompatibilis gazdaalkalmazással indítsd el a
`docker run --rm --interactive` programot a környezeti változók továbbításával, vagy küldj neki kéréseket
egy tesztkliensen keresztül. Ne használj pszeudo-TTY-t, mert az megrongálhatja az stdio keretezését.

Az adatbázishoz vezető útvonalnak elérhetőnek kell lennie **a konténerből**; a konténerben a
`localhost` nem a gazdagép PostgreSQL-figyelője. Használj jóváhagyott privát
kapcsolatot és megfelelő TLS-konfigurációt. Ne tedd elérhetővé a megosztott adatbázist
minden hálózati interfészen csak azért, hogy a példa csatlakozhasson.

Az értékesítési/séma/állapotellenőrző eszközeihez nincs szükség szolgáltatói hitelesítő adatokra. A konténerben végzett
kereséshez ezenfelül jóváhagyott, nem interaktív Entra-hitelesítő adat vagy
megfelelő gazdagépen felügyelt identitás szükséges. A fejlesztő gazdagépen végzett Azure CLI-bejelentkezése
nem áll automatikusan rendelkezésre a lemezképben. Soha ne építs hitelesítő adatokat a rétegekbe.

Építsd meg, futtasd és vizsgáld át a konténert a saját környezetedben. Egy szintaktikailag érvényes
Dockerfile nem bizonyítja, hogy az alaplemezkép, a bináris wheel-csomagok vagy a konténer hálózata
minden platformon működik.

## Távoli Container Apps-üzembe helyezés megtervezése

Az Azure Container Apps bejövő forgalmat kezelő/figyelő munkaterhelést vár; egy stdio-folyamat
nem hálózati szerver. Ne helyezd ezt a lemezképet nyilvános bejövő forgalom mögé,
és ne nevezd működő MCP-végpontnak. **A bejövő forgalom útvonala** az az útvonal, amelyen a hálózati
kérések belépnek egy szolgáltatásba; a **figyelő** egy porton fogadja ezeket a kéréseket.

A távoli bővítési feladathoz először valósítsd meg és teszteld a
[HTTP-jogosultságkezelési határt](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Használd a hivatalos SDK aktuális, állapot nélküli Streamable HTTP alkalmazását kérelemhez kötött
identitással. A jogosultságkezelési metaadatokat tartsd nyilvánosan elérhetővé az előírások szerint, védd az eszközök útvonalait,
és ellenőrizd a Host/Origin értékét a megfelelő rétegben. Ne használj kapcsolat-
affinitást, munkamenet-sütit vagy példányszintű globális bérlőt a jogosultság hordozására.

Jóváhagyott Azure-eszközökkel és felülvizsgált infrastruktúrasablonnal:

1. Válaszd ki a kívánt előfizetést/erőforráscsoportot, régiót, privát hálózatot,
   regisztrációs adatbázist és költségkeretet. Az erőforrások létrehozása előtt tekintsd át a javasolt változtatásokat.
1. Építs/vizsgálj át egy lemezképet a hitelesített HTTP-bővítéshez; rögzítsd a megváltoztathatatlan
   hashértékét, a feloldott függőségeket, a forráskód-revíziót és a protokollra vonatkozó bizonyítékokat.
1. Hozz létre PostgreSQL Flexible Server-példányt privát kapcsolattal és TLS-sel,
   engedélyezd a pgvector bővítmény jóváhagyott verzióját, és különítsd el az erőforrás-létrehozási,
   adatbetöltési és csak olvasási jogosultságú futtatókörnyezeti identitásokat.
1. Állíts be felügyelt identitást az Azure OpenAI eléréséhez, valamint titokhivatkozásokat
   a fennmaradó hitelesítő adatokhoz. Ne tárolj kapcsolati karakterláncokat a forráskód-kezelőben.
1. Konfiguráld a Container Apps figyelőjét/célportját, az explicit bejövőforgalmi szabályzatot,
   a kérések időkorlátait, az erőforráskorlátokat és az engedélyezési szerver metaadatait.
1. Telepíts korlátozott stagingkörnyezetbe, és futtass protokoll-, token-,
   Origin/Host-, bérlőizolációs, megszakítási és függőséghibával kapcsolatos teszteket.
1. Csak az ellenőrzések sikeres teljesítése után léptesd tovább; őrizd meg a korábbi lemezképet/konfigurációt
   a visszaállításhoz. A nem használt gyakorlati erőforrásokat a jóváhagyott eljárással távolítsd el.

Ezek operátor által irányított feladatok, nem végrehajtott erőforrás-létrehozási parancsok vagy
éles használatra kész infrastruktúrasablon. Az alapértelmezett labortesztekkel nem jön létre Azure-erőforrás vagy
számlázható üzembe helyezés.

## A skálázás és a rendelkezésre állás korlátozása

A lehetséges összes kapcsolat számát így méretezd: **a replikák száma szorozva a kapcsolatkészlet maximális méretével**,
hagyj tartalékot az adminisztrációhoz, a migrációkhoz és az adatbetöltéshez. A skálázást
a mért párhuzamos munkaterhelésre, a kapcsolatkészletre várakozásra, a késleltetésre és a szolgáltatói kvótára alapozd, ne csupán
a CPU-k számára. Kerüld el az újrapróbálkozási viharokat szolgáltatói korlátozás vagy adatbázis-feladatátvétel után.

Engedélyezd a szervezet által előírt PostgreSQL magas rendelkezésre állást (HA),
az adott időpontra történő helyreállítást,
a karbantartási időablakot és a biztonsági mentések megőrzését. Teszteld a helyreállítást és a feladatátvételt
a tényleges szolgáltatási szinten; a HA rendelkezésre állása nem garantálja az alkalmazás
helyes működését. A csak olvasási alkalmazástranzakciókhoz is biztonságos újrapróbálkozási és
megszakítási szabályzatok szükségesek.

## Üzembehelyezési folyamat meghatározása

Használj CI-t az alkalmazás telepítésére/tesztelésére, az SQL/konfiguráció elemzésére, a
lemezkép összeállítására és vizsgálatára, valamint egy megváltoztathatatlan műtermék közzétételére. Az üzembe helyezés maradjon védett szakaszban,
a környezet kifejezett jóváhagyásával, korlátozott hatókörű identitással és visszaállítási feltételekkel.
Ne adj át védett titkokat nem megbízható kódot futtató feladatoknak.

Az üzembe helyezés után figyeld az eszközök hibaarányát, a p95 késleltetést, az adatbázis-kapcsolatkészletre várakozást,
a szolgáltatói korlátozást és a tárolóizoláció miatti elutasításokat. Ellenőrizd újra a protokoll verzióját
a tényleges belépési ponton; egy helyi SDK-teszt nem bizonyítja az átjáró működését.

## Gyakorlat

Készíts elfogadási jegyzőkönyvet egy stagingkörnyezetbe történő üzembe helyezésről: forráskód-revízió, lemezkép
hashértéke, szolgáltatásbeállítások, hitelesítés kibocsátója/célközönsége/hatáskörei, adatbázisszerepkör, replika-
és kapcsolatkorlátok, végrehajtott negatív tesztek, a helyreállítás bizonyítékai és a visszaállítás
felelőse. Ne nevezd az üzembe helyezést éles használatra késznek, amíg az előírt
ellenőrzések nem fejeződtek be.

Ellenőrizd a megértésed: a mellékelt lemezkép stdio-t használ, és nincs HTTP-
figyelője. Egy nyilvános belépési pont önmagában nem alakítja hitelesített MCP-szerverré.

## Választható feladat: ugyanazon hívás futtatása két valódi replikán

[Ugyanazon hívás futtatása két valódi replikán](two-replicas/README.md) (45–60 perc)
két külön szerverfolyamatot indít egy körkörös elosztást végző proxy mögött, egy
közös tárolóval. A folyamat közben újraindítasz egy replikát, biztonságosan újrapróbálkozol egy
műveleti kulccsal, követsz egy W3C-nyomkövetést mindkét replikán át, és a mért
darabszámokat költségszámítási bemenetté alakítod. Az Azure Container Apps-sablon opcionális, és
költségkeret korlátozza; az értékelt ellenőrzések helyben futnak.

## Amit megtanultál

A csomagolás, a hálózati kiszolgálás, a hitelesítés és a felhőüzemeltetés különböző
feladatok. [Előző: VS Code-integráció](../09-VS-Code/README.md) |
[Következő: monitorozás](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->