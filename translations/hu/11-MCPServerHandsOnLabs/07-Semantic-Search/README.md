# Szemantikus keresés integrációja

Ez a lecke a következőket célozza: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a CPython **3.13.17**, **mcp 2.3.0**, és az opcionális Inspectort **2.18.0**.
A [szolgáltató- és adattáradapterek](../../../../11-MCPServerHandsOnLabs/solution/retail.py) és
[a betöltési parancs](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) ennek a szakasznak a futtatható forrásai.
A beállítás és a felhőerőforrások létrehozásának idejét nem számítva 45–90 percet szánjon rá. Végezze el a következőket:
[eszközfejlesztés](../06-Tools/README.md). Az éles betöltéshez és kereséshez szükséges
a 04. labor adatbázisa és a 03. labor opcionális szolgáltatókonfigurációja;
az adaptertesztek egyik szolgáltatást sem igénylik.

## Tanulási célok

- Integrálja az Azure OpenAI beágyazásokat a Microsoft Foundryban.
- Használjon pgvector-koszinusz-hasonlóságot.
- Készítsen természetes nyelvű termékkeresést.
- Kombinálja a teljes szöveges és vektoros jeleket.
- Mérje és optimalizálja a vektorlekérdezéseket.
- Készítsen ajánlásokat a termékek hasonlósága alapján.

## A betöltés és a visszakeresés maradjon kompatibilis

A beágyazás numerikus reprezentáció, nem dokumentumazonosító vagy
jogosultság. Csak akkor hasonlítsa össze a vektorokat, ha kompatibilis
modell-/telepítési beállításokkal és dimenziókkal készültek. Ez a példa 1536 dimenziót kér,
és a következőként tárolja: `vector(1536)`. Olyan telepítést válasszon, amely támogatja ezt a kérést;
ne feltételezze a kompatibilitást a felhasználó által választott telepítési név alapján.

Az alkalmazás szolgáltatóadaptere az erőforrás végpontját és a következőt használja:
`/openai/v1/embeddings`. A kérés `model` értéke a tényleges telepítési név.
Külön Entra-hozzáférési tokent szerez be a szolgáltatóhoz, és nem továbbít
MCP-tokent. Lásd a [hivatalos beágyazási útmutatót](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Nincs visszaesés véletlenszerű vektorokra vagy kitalált rangsorokra. A HTTP-hibák
látható hibák; a hibás, nem véges, nulla értékű vagy rossz hosszúságú vektorokat a rendszer elutasítja.
A befecskendezett szolgáltató tesztje ellenőrzi a kimenő kérés és a válasz alakját,
de egy valódi telepítés és identitás ellenőrzéséhez éles hívásra van szükség
megfelelő hitelesítő adatokkal.

## Termékvektorok létrehozása

Végezze el az [adatbázis beállítását](../04-Database/README.md) és a
[szolgáltató konfigurálását](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Tekintse át a leírásokat, mielőtt bármely külső szolgáltatónak elküldené őket. A
mellékelt rekordok szintetikusak; a valódi katalógus-/és ügyféladatokra további
adattárolási helyre és bizalmasságra vonatkozó követelmények vonatkozhatnak.

Adja meg `INGEST_DATABASE_URL` kizárólag a betöltési folyamatot üzemeltető számára, a következő használatával:
a 04. laborból örökölt `mcp_ingest` külön korlátozott bejelentkezés. Ez olvashatja
a termékleírásokat és végezhet beágyazás-feltöltést az üzletre korlátozott szabályzatok szerint, de nem
módosíthat értékesítési vagy ügyféladatokat. Ez különbözik a futásidejű bejelentkezéstől. A betöltés
nem kap tetszőleges szöveget MCP-hívótól, és nem érhető el eszközként.

A `solution`könyvtárból futtassa:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Adja meg továbbá a `DATABASE_URL` változót, valamint a `ALLOWED_STORES` értéket a
[megoldás beállításánál](../solution/README.md#run-against-real-dependencies)leírtak szerint, és
a 03. labor szolgáltatóbeállításait. A betöltőprogram nem jelenít meg sikerüzenetet:
a normál kilépés azt jelenti, hogy a folyamat befejeződött; hiba esetén hibaüzenet jelenik meg. Ezután törölje
a betöltési DSN-t a terminálból a következő paranccsal: `Remove-Item Env:INGEST_DATABASE_URL`.

A betöltés minden tranzakciót üzlet szerint korlátoz, a valódi szolgáltatót a tranzakción kívül hívja meg,
majd a visszakapott vektort SQL-értékként köti be. Nem
tart nyitva adatbázis-tranzakciót, amíg egy külső beágyazási kérésre vár.
Az újbóli futtatás frissíti a meglévő `(store_id, product_id)` beágyazásokat.

A kis labor egyetlen konfigurált telepítést használ, és nincs beágyazási gyorsítótára. Modell
migrációja esetén építse újra a vektorkorpuszt egy verziózott tábla/indexében, majd
váltson át atomikusan a lekérdezésekben; ne keverje a régi/és az új vektorokat. Egy éles gyorsítótár kulcsának
tartalmaznia kell az ügyfelet,/az adatbesorolást, a modellverziót, a dimenziókat és
a normalizált szöveget, korlátozott mérettel, lejárattal és érvénytelenítéssel.

## Szemantikus és hibrid visszakeresés összehasonlítása

Hívja meg a `search_products` függvényt egy kompatibilis gazdagépen keresztül, például az opcionális
[VS Code-beállítással](../09-VS-Code/README.md), a következőkkel:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Ez az eszköz argumentumait tartalmazó objektum. Az eszköz a jogosultság ellenőrzését **megelőzően**
hajtja végre, így a hozzáférés megtagadásakor sem a szolgáltatónál nem történik művelet, sem
adatbázis-olvasás. A mellékelt `client.py` csak azt mutatja be, `sales_summary` hogy hogyan kell kinéznie;
nem hajtja végre ezt a keresést. Kompatibilis gazdagép nélkül használja inkább az offline
szolgáltató- és protokollteszteket; ezek nem végeznek éles keresést.

A szemantikus mód a következő alapján rangsorol: `1 - cosine_distance`. A hibrid mód ezt a pontszámot kombinálja
a PostgreSQL teljes szöveges rangsorolásával, a mintában megadott 0,7-es és 0,3-as súlyokkal.
Ezek a pontszámok nem kalibrált relevanciavalószínűségek, és a súlyok sem
bizonyítékokon alapuló optimumok. Az azonos pontszámok rangsorolását egy determinisztikus termékazonosító szerinti döntetlenfeloldás stabilizálja.
A rangsor így azonos pontszámok esetén is stabil.

A rögzített hibrid lekérdezés az áttekinthetőséget és a kis adathalmazon való pontos kiértékelést helyezi előtérbe.
Nem állítja, hogy hatékony HNSW-jelölt-visszakeresést biztosít. Nagyobb adathalmaz esetén hasonlítsa össze
az ügyfél szerint szűrt jelölthalmazokat, a reciprok rangfúziót és a pontos alapértékeket,
mielőtt módosítaná a visszakeresés viselkedését. A reciprok rangfúzió a rangsorokat úgy kombinálja,
hogy az egyes elemek listabeli pozícióját veszi alapul; a visszahívás azt méri, hány releváns
elemet talál meg a keresés. A visszahívást az RLS-szűrés után értékelje ki.

## Kapcsolódó termékek ajánlása

`recommend_products(store_id, product_id, limit)` beolvassa a kiinduló termék vektorát
ugyanabban az üzleti környezetben, hasonló termékeket kérdez le, és kizárja a kiinduló terméket.
Egy másik üzlet termékazonosítója nem kerüli meg az RLS-t vagy az alkalmazás üzletre vonatkozó
ellenőrzését. A hiányzó beágyazások egyértelmű hibát eredményeznek.

A keresés visszaadja a forrásként szolgáló termékazonosítókat, neveket, leírásokat és a hasonlóságot. Egy gazdagép
ezeket a tényeket felhasználhatja a visszakereséssel bővített generálás kontextusaként, hivatkozásokkal
és az utasítások, illetve/az adatok elkülönítésével. Ez a példa nem talál ki csevegőmodell-
telepítést, és nem küldi el csendben a keresési eredményeket egy második szolgáltatónak.

## Gyakorlás

Állítson össze egy kis relevanciahalmazt: lekérdezésszöveget, engedélyezett üzletet, várt termékeket,
valamint szándékosan irreleváns elemeket. Hasonlítsa össze a szemantikus és a hibrid keresés visszahívását rögzített
korláttal, késleltetéssel és szolgáltatói költséggel. Vegyen fel üres találatokat és olyan üzletet is, ahol
nincsenek vektorok. Soha ne állítson ilyen méréseket szimulált szolgáltatói válaszok alapján.

Futtassa először a szolgáltatóadapter tesztjeit innen: `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

A teszteknek hiba nélkül kell lefutniuk; befecskendezett szolgáltatót használnak.
Éles betöltés után ellenőrizze a vektorok számát,/az üzletenkénti dimenziókat, és futtasson keresést
a futásidejű szerepkörrel. Jegyezze fel a tényleges modell/telepítési/verzióját és a dátumokat
a méréseivel együtt.

Ellenőrizze, hogy megértette-e: ha a szolgáltatói beágyazások sikertelenek, a keresés
hibaüzenetet ad, nem pedig kitalált eredményeket. Az éles relevancia-összehasonlításhoz
kompatibilis modell- és dimenzióbeállításokkal létrehozott valódi vektorok szükségesek.

## A tanultak

A hasznos visszakereséshez kompatibilis vektorok, ügyfelek elkülönítése és mért
relevancia szükséges. [Előző: eszközfejlesztés](../06-Tools/README.md) |
[Következő: tesztelés és hibakeresés](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->