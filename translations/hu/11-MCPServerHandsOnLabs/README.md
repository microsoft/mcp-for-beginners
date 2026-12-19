# MCP-adatbázis- és adatlekérési laborok

Ez a lecke a következőt veszi célba: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a választható, haladó tanulási út a 10. modul után következik, és a korábbi MCP-koncepciókat alkalmazza
egy kiskereskedelmi forgatókönyvre. PostgreSQL-alapú, csak olvasásra jogosult kiskereskedelmi analitikai szervert építünk,
sorszintű biztonsággal (RLS), valamint termékek visszakeresésével az Azure OpenAI in Microsoft
Foundry szolgáltatásban. Használd a következőket: **CPython 3.13.17**, **mcp 2.3.0**, és opcionálisan a
**MCP Inspector 2.18.0**.
A [rögzített függőségek](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) és a
[futtatható megoldás](./solution/README.md) ehhez a tananyaghoz tartozik.
A visszakereséssel kiegészített generálás (RAG) a visszakeresett adatokat használja a modell válaszának
megalapozásához. A többlépéses kérés (MRTR) lehetővé teszi, hogy a szerver hiányzó adatot kérjen az ügyféltől
a művelet befejezése előtt.

## Válaszd ki a következő laborodat

Ez a 13 labor ugyanazt az alkalmazást használja; nem különálló szerverek. Számolj
laboronként 45–90 perccel, a beállítás, a letöltések és a felhő-erőforrások üzembe helyezése nélkül.
A korai laborok bemutatják a kialakítást; a későbbiek a beállításra és az adatbázissal kapcsolatos
munkára épülnek. A felhős és a gazdagépen végzendő gyakorlatok opcionálisak, és további szolgáltatásokat igényelnek.
Ez az oktatási példa nem jelent éles környezetre vonatkozó tanúsítványt.

| Lecke | Fókusz | Forrás vagy gyakorlat |
| --- | --- | --- |
| [00 Bevezetés](./00-Introduction/README.md) | Az MCP előnyei, kiskereskedelmi követelmények, architektúra, vállalati minták, technológiák | Üzleti indoklás és bizalmi határok |
| [01 Architektúra](./01-Architecture/README.md) | Rétegek, több-bérlős működés, kapcsolatkészletezés, erőforrás-élettartam, hibák és kompromisszumok | `server.py`, `retail.py`, `schema.sql` |
| [02 Biztonság](./02-Security/README.md) | RLS, Azure-identitás, jogosultságkezelés, naplózás, tesztelés és fenyegetések kezelése | Rendszerazonosító-ellenőrzések, tranzakcióhoz kötött helyi kontextus, aktuális HTTP-jogosultságkezelési terv |
| [03 Beállítás](./03-Setup/README.md) | Eszközök, Azure-erőforrások kiépítése, konténerek, kapcsolat, hibaelhárítás, munkafolyamat | Először offline beállítás; opcionális, üzemeltető által vezérelt szolgáltatások |
| [04 Adatbázis](./04-Database/README.md) | Kiskereskedelmi séma, pgvector, RLS, szintetikus adatok, teljesítmény, biztonsági mentés és helyreállítás | `schema.sql`, `seed.sql`, valós adatbázis-ellenőrzés |
| [05 Szerver](./05-MCP-Server/README.md) | SDK-szerver, kapcsolatkészletezés, introspekció, lekérdezés-végrehajtás, kontextus, állapotellenőrzés, helyi tesztelés | Hivatalos `MCPServer`, felderítés, stdio-összeállítás |
| [06 Eszközök](./06-Tools/README.md) | Érvényesítés, biztonságos lekérdezések, introspekció, analitika, hibák, optimalizálás | Öt irányított eszköz és MRTR-áruházválasztás |
| [07 Keresés](./07-Semantic-Search/README.md) | Beágyazások, pgvector, szemantikus/hibrid keresés, optimalizálás, ajánlások | Szolgáltatóadapter, adatbetöltés, rangsorolás és ajánlóeszközök |
| [08 Tesztelés](./08-Testing/README.md) | Egységtesztek/és integrációs tesztek, hibakeresés, valósághű terhelés, monitorozás, CI | Offline SDK/protokolltesztek, valamint választható, éles RLS-teszt |
| [09 VS Code](./09-VS-Code/README.md) | Gazdagép-beállítások, csevegés, hibakeresés, promptok, munkaterület és több szerver | Aktuális stdio-konfiguráció és explicit kérésargumentumok |
| [10 Üzembe helyezés](./10-Deployment/README.md) | Többlépcsős konténer, Container Apps, hálózatkezelés, PostgreSQL HA, CI/CD, skálázás, monitorozás | Stdio-konténer és feltételekhez kötött távoli üzembehelyezési gyakorlat; választható [két replikás labor](./10-Deployment/two-replicas/README.md) |
| [11 Monitorozás](./11-Monitoring/README.md) | Application Insights, naplók, metrikák, riasztások, irányítópultok, üzemeltetési útmutatók | Helyi telemetria és opcionális felhőmegfigyelhetőségi gyakorlatok |
| [12 Bevált gyakorlatok](./12-Best-Practices/README.md) | Teljesítmény, megerősítés, skálázás, üzemeltetés, költség, közösség | Mérhető záróprojekt és éles üzembe vételi feltételek |

## Kezdés itt

**Előző tanulási út:** [10. modul](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Ha már rendelkezel hasonló tapasztalattal MCP-szerver és -ügyfél futtatásában,
folytasd ezzel a választható szakasszal. Hasznos a Python, a parancssor, az alapvető
SQL és a környezeti változók ismerete.
Olvasd el [a bevezetőt](./00-Introduction/README.md), majd haladj sorban a laborokon
végig. Kezdd az [offline tesztekkel](./solution/README.md#run-without-external-services)
mielőtt bármit üzembe helyeznél. A Python és a függőségek letöltése szükséges;
az offline tesztekhez nincs szükség Azure-ra, PostgreSQL-re, Dockerre vagy VS Code-ra.

Az alkalmazás névvel ellátott, paraméterezett olvasási műveleteket tesz elérhetővé korlátozás nélküli,
a modell által írt SQL helyett. A biztonságos lekérdezésekről szóló lecke az introspekciót és az
analitikát is bemutatja, de nem állítja be a SQL-kulcsszavak szűrését biztonsági határként.
Az áruház kiválasztása minden hívásnál explicit; ha nincs megadva, a rendszer
többlépéses kérést (MRTR)használ, nem pedig kapcsolatállapotot.

## Válaszd ki a megfelelő ellenőrzéseket

Az offline tesztek a **hivatalos SDK tényleges**, felderítését, a JSON-RPC stdio-t, a
kötelező `resultType`verzióelutasítást, mind az öt eszközt, az MRTR-t, az argumentumok
érvényesítését, a stderr-alapú üzemeltetői naplózást és a befecskendezett adatbázis-/szolgáltató határait tesztelik.
Ezek azonban **nem** bizonyítják a PostgreSQL RLS, a pgvector-rangsorolás minősége, az Azure-identitás,
a Foundry üzembehelyezési rendelkezésre állása, a VS Code együttműködési képessége, a konténerbuildek
vagy az Azure-infrastruktúra működését.

Az éles adatbázisteszt csak akkor fut le, ha a `TEST_DATABASE_URL` már meglévő
üzembe helyezett, feltöltött adatokkal rendelkező, eldobható laboradatbázist jelöl. E beállítás nélkül a pytest
kihagyja az éles tesztet; az RLS ellenőrzéséhez használj valódi adatbázist. Az alapértelmezett tesztparancs
nem helyez üzembe felhő-erőforrásokat, nem indít Dockert, és nem jár felhőköltséggel.

## Hivatalos hivatkozások

- [Verzióelőzmények](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Jogosultságkezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Biztonsági bevált gyakorlatok](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP-közösség](https://modelcontextprotocol.io/community/communication)

A záróprojekt után folytasd a [12. modullal](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->