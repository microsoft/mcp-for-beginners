# Adatbázis-tervezés és séma

Ez a lecke a következőkre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a CPythont **3.13.17**, **mcp 2.3.0**, és az opcionális Inspectort **2.18.0**.
A lecke SQL-kódja adatbázis-beállítás, nem önálló MCP-szerver.
A telepítést és az erőforrások létrehozását nem számítva 45–90 percet szánjon rá. Végezze el a
[beállítást](../03-Setup/README.md); az éles gyakorlat ezen felül egy
eldobható PostgreSQL-telepítést, pgvectort `psql`és egy erőforrás-létrehozó szerepkört igényel.

## Tanulási célok

- Több-bérlős kiskereskedelmi séma megtervezése.
- A PostgreSQL és a pgvector használata.
- Az RLS beállítása az adatok elkülönítéséhez.
- Szintetikus tesztadatok előállítása.
- Kiskereskedelmi lekérdezések optimalizálása mért végrehajtási tervek alapján.
- A biztonsági mentési és helyreállítási eljárások/megvalósítása és ellenőrzése.

## Alakítson ki koherens kiskereskedelmi adatmodellt

Olvassa el a [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) fájlt az elejétől a végéig, mielőtt alkalmazná.
A fájl hat táblát hoz létre bérlőkulcsokkal:

| Tábla | Rendeltetés | Fontos kapcsolat |
| --- | --- | --- |
| `stores` | Bérlők nyilvántartása | `store_id` elsődleges kulcs |
| `products` | Katalógus, ár és készlet | `(store_id, product_id)` |
| `customers` | Szintetikus ügyfélrekordok | `(store_id, customer_id)` |
| `sales` | Dátumozott ügyfélvásárlások | Összetett ügyfél-idegen kulcs |
| `sale_items` | A termék mennyisége és ára az eladás időpontjában | Összetett eladási és termék-idegen kulcsok |
| `product_embeddings` | Keresési vektorok | Összetett termék-idegen kulcs |

Az eladáskori árnak a tételsorhoz kell tartoznia, így a katalógus későbbi árváltozásai nem
írják át a korábbi bevételi adatokat. A numerikus korlátozások megakadályozzák a negatív árakat és
készletértékeket, valamint a nem pozitív eladási mennyiségeket. Az összetett kulcsok megakadályozzák az üzletek közötti
hivatkozásokat akkor is, ha az üzletek ugyanazokat a numerikus termék-/vagy ügyfélazonosítókat használják.

Mind a hat táblán engedélyezett és kényszerített az RLS. A SELECT szabályzat összehasonlítja a `store_id`
tranzakcióhoz kötött beállítással, és nem ad vissza sorokat, ha ez a beállítás
hiányzik/vagy üres. A `mcp_reader` szerepkör csak SELECT-jogosultságot kap.

## Hozzon létre egy eldobható labor-adatbázist

Használjon elkülönített PostgreSQL-telepítést, amelyben elérhető a pgvector, és egy
jelszóval védett, csak loopback interfészen figyelő vagy jóváhagyott privát szolgáltatást. Ne engedélyezze a
trust hitelesítést, ne tegyen közzé megosztott gazdagépet, és ne használjon újra éles adatbázist.

Operátorként hozzon létre egy **új, üres, erre a célra fenntartott adatbázist** a jóváhagyott
adatbázis-kezelő eszközeivel. Például, ha telepítve vannak a PostgreSQL `createdb` és `psql` eszközei,
először védett libpq-konfigurációban válassza ki a kívánt gazdagépet és az erőforrás-létrehozó felhasználót. Az erőforrás-létrehozó identitásnak jogosultsággal kell rendelkeznie
az adatbázis, a szerepkörök és a bővítmény létrehozásához. Megosztott fürtön először ellenőrizze, hogy a
szerepkörnevek
és `mcp_reader` nevek `mcp_ingest` nincsenek-e már használatban: a szerepkörök
fürtszinten érvényesek.

A következő parancsok innen futnak: `solution`. Használjon jelszókérést vagy védett
hitelesítőadat-fájlt; ne ágyazzon jelszót a parancsba:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` siker esetén általában nem ír ki semmit; minden `psql` parancs végén
`COMMIT`áll. Ha bármelyik parancs hibával tér vissza, álljon meg. A fájlok objektumokat hoznak létre; nem törölnek
meglévő adatbázisokat, és nem írják felül csendben a korábbi laborfeladatokat. Az adatok betöltéséhez
erőforrás-létrehozó szuperfelhasználó szükséges, mert a kényszerített RLS a szokásos tulajdonosokra is vonatkozik.

Ebben a dedikált fürtben hozzon létre egy nem tulajdonosi bejelentkezési szerepkört, amely örökli a
`mcp_reader`jogosultságokat. Használjon interaktív jelszókérést, ne véglegesített SQL-jelszót:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

A psql-ben futtassa a következőt: `\password zava_app`, majd az adatbázis-hozzáférési szabályzat szerint szükség esetén adjon CONNECT-jogosultságot a dedikált laboradatbázishoz. Tartsa külön az erőforrás-létrehozó és az adatbetöltő szerepkört
a
szerepkörtől. Ellenőrizze, hogy a futtatókörnyezeti bejelentkezés ne tudjon `zava_app`objektumokat létrehozni a
vagy a `public` sémában; `retail`vonja vissza a nyilvános séma létrehozási jogosultságait
is, ha a fürt alapértelmezett beállításai még megadják ezeket.

A beágyazási lépéshez hozzon létre egy **másik** bejelentkezési szerepkört, amely örökli a `mcp_ingest`
jogosultságait, és interaktívan állítsa be a jelszavát:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

A séma olvasási hozzáférést, valamint kizárólag a beágyazásokon végrehajtható INSERT/és UPDATE műveleteket biztosít ennek a csoportnak,
üzlethez kötött írási szabályzatokkal. Nem engedélyezi az értékesítési adatok vagy az/ügyfelek módosítását, és a futtatókörnyezeti bejelentkezésnek sem ad
tagságot. Ezt a bejelentkezést csak a következőhöz használja: `INGEST_DATABASE_URL`.

Az adatbetöltő fájl két üzletet, három terméket, szintetikus ügyfeleket és ismert végösszegű
eladásokat tartalmaz. Nem tartalmaz **kitalált beágyazásokat**. Futtassa
a dedikált erőforrás-létrehozó szuperfelhasználóként; a kényszerített RLS szándékosan nem indok arra,
hogy írási jogosultságot adjon a futtatókörnyezeti szerepkörnek.

## Ellenőrizze a tényleges elkülönítést

Állítsa be a `TEST_DATABASE_URL` korlátozott futtatókörnyezeti bejelentkezéssel, majd futtassa az
[éles RLS-tesztet](../solution/README.md#verify-real-postgresql-isolation).
Ellenőrzi a hiányzó környezeti beállítást, mindkét üzletet egyetlen kapcsolatot használó kapcsolatpoolon, az egyidejű kéréseket, a visszagörgetés utáni takarítást és a megtagadott írási műveleteket.
Az offline tranzakciós szimulációk nem bizonyítják az RLS működését.

A PostgreSQL-elemző nem bizonyítja, hogy létezik a pgvector-bővítmény, vagy hogy a szerepkör-jogosultságok és szabályzatok működnek. Futtassa az
éles tesztet a saját adatbázisán, hogy ellenőrizze ezeket a tulajdonságokat.
a saját adatbázisán, hogy ellenőrizze ezeket a tulajdonságokat.

## Ismerje meg a vektortárolást és az indexeket

A példa a következőket használja: `vector(1536)`, koszinusztávolságot és HNSW-indexet. Ez
kifejezett sémaválasztás, nem állítás minden modell kimenetéről. Az adatbetöltéshez és a
lekérdezési beágyazásokhoz ugyanazt a telepítési/modellkonfigurációt és dimenziót kell használni.
Tekintse át a [szemantikus keresést](../07-Semantic-Search/README.md) a vektorok létrehozása előtt.
A koszinusztávolság a vektorok irányát hasonlítja össze. A Hierarchical Navigable Small World
((HNSW)) egy index, amely hatékonyan találja meg a közeli vektorokat.

A korlátozott értékesítési lekérdezéshez tartozik egy `(store_id, sold_on)` index. A termékleírások
általánosított invertált indexszel rendelkeznek ((GIN)) a teljes szöveges kereséshez. Az egyszerű
kombinált hibrid rangsorolási lekérdezés nem feltétlenül
használja optimálisan sem a szöveges, sem a/vektorindexet; kis laboradatbázisokban maradjon a pontos rangsorolásnál,
majd valós adatokon értékelje a jelöltlekérdezés/összefésülését és a bérlőket figyelembe vevő végrehajtási terveket.

Használja a `EXPLAIN (ANALYZE, BUFFERS)` reprezentatív, csak olvasási lekérdezéseken egy teszt
adatbázisban. Hasonlítsa össze a végrehajtási terveket és az eredményeket az indexelés előtt/és után. Ne kényszerítse a
`enable_seqscan=off`beállítást, ne állítson be privilegizált szerverbeállításokat szokásos kapcsolatpool-
kapcsolatokon, és ne állítson mérés nélkül semmit a teljesítményről.

## Biztonsági mentési és helyreállítási gyakorlat

A jóváhagyott `pg_dump`eszközök használatával kizárólag a dedikált laboradatbázisról készítsen egyéni
formátumú biztonsági mentést. Állítsa helyre egy **másik, üres, eldobható adatbázisba** a `pg_restore`
segítségével, és hiba esetén álljon le. A szerepkörök fürtszintű objektumok; hozza létre újra körültekintően a korlátozott
szerepkör tagságát, és a visszaállítás után ellenőrizze a jogosultságokat.

Ellenőrizze a sorok számát, az ismert bevételi végösszegeket, a vektordimenziókat, a környezeti beállítás nélküli RLS-tiltást,
valamint az engedélyezett üzlethez tartozó eredményeket a visszaállított adatbázisban. Attól, hogy egy fájl
megtalálható a lemezen, még nem tekinthető sikeres helyreállítási tesztnek. Kezelje az adatmentési fájlokat
érzékeny adatként, és tartsa be a szervezete megőrzési szabályzatát.

Ellenőrizze, hogy megértette-e: a futtatókörnyezeti bejelentkezés nem lehet a táblák tulajdonosa, és nem kerülheti meg az
RLS-t. Az adatbetöltő Seattle-re vonatkozó bevétele két esőkabát esetén `"160.00"` összegű;
az éles teszt ezt a valódi adatbázison ellenőrzi.

## A tanultak összefoglalása

A séma integritása, a legkisebb jogosultság elve, az RLS és a tranzakciók hatóköre kölcsönösen erősítik
egymást. [Előző: beállítás](../03-Setup/README.md) |
[Következő: szerver megvalósítása](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->