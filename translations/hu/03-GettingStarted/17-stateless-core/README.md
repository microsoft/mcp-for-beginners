# Állapotmentes kérések és explicit kezelőazonosítók

Ez a lecke a következőket célozza: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hozz létre egy kosarat az A szerveren, majd adj hozzá egy dokumentumot a B szerveren. Egy egyszerű
round-robin átjáró ragadós útválasztás nélkül váltogatja a kéréseket. A kosár
alkalmazásadat, nem protokoll-munkamenet.

## Tanulási célok

- Fedezz fel egy STDIO-n keresztül elérhető szervert, és válassz egy támogatott protokollverziót.
- Küldj független kérésmetaadatokat és a hozzájuk illő HTTP-útválasztási fejléceket.
- Adj át a hívások között egy szerver által létrehozott kezelőazonosítót, és minden használatát engedélyezd.
- Cseréld le a Roots elemet egy engedélyezőlistán szereplő dokumentumargumentumra.
- Figyeld meg a `resultType`értékeket, a privát gyorsítótárra vonatkozó jelzéseket és a verzióhibákat a vezetéken.

## Előfeltételek

Végezd el [az első szerveredről szóló leckét](../01-first-server/README.md) és
[az első kliensedről szóló leckét](../02-client/README.md). Válassz egy helyi megvalósítást:

| Nyelv | Futtatókörnyezet | Rögzített SDK | Útmutató |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-megoldás](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Moduláris csomagok 2.4.0; Node-adapter 2.1.2 | [TypeScript-megoldás](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` és ASP.NET Core-integráció 2.4.1 | [C# megoldás](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (modern API) | [Java-megoldás](solution/java/README.md) |
| Rust | Rust 1.100.1, 2024-es kiadás | `rmcp` 3.12.1 | [Rust-megoldás](solution/rust/README.md) |

Nincs szükség felhőerőforrásokra, modell-API-ra vagy privát hitelesítő adatokra. Az első
stabil, támogató SDK-kiadások a
[támogatási minimumokat tartalmazó táblázatban](../../working/mcp-2026-07-28-migration.md#sdk-support).
Ezek a példák a frissebb repository-célverziókat rögzítik, nem térnek vissza ezekre a
minimumokra. Mind az öt szerver megfelel ugyanazoknak a `test_protocol.py` és
`test_transcript.py` vezetékes teszteknek. A Java- és Rust-portok csak az alapvető
cserét fedik le: a felderítést, a kérésenkénti `_meta`, `-32022`adatokat, a rendezett `tools/list`,
kéréseket és a kosár kezelőazonosítóját. A README-fájlok felsorolják, hogy mit nem fednek le.

## A gyakorlat futtatása

A választott megoldás mappájában kövesd a beállítási utasításokat. Először futtasd a klienst:
ez elindít egy valódi STDIO-szervert, és próbát tesz a felderítéssel, nem pedig abból indul ki, hogy egy
csomag rögzített verziója bizonyítja a kompatibilitást. HTTP-módban indítsd el a szervert az egyik terminálban,
majd futtasd a klienst a `--url http://127.0.0.1:8017/mcp` paranccsal egy másik terminálban.

A HTTP-program egy folyamaton belül két független MCP-figyelőt és egy átjárót indít el.
Mindkét figyelő ugyanazt a korlátozott méretű alkalmazástárat használja. A program ezt írja ki:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

A kliens létrehoz egy kosarat, majd átadja a kiszámíthatatlan `basket_id` értékét a
`add_document` részére, a következővel: `document: "guide"`. A kimenet tartalmazza a `guide`részt; a Python emellett
kiírja, hogy `Created on A; continued on B` (a sorrend megfordítható).
A protokolltesztek minden nyelven ellenőrzik, hogy a létrehozási és a folytatási kérés különböző
replikákhoz jut el.

Minden HTTP-kérés tartalmazza a `Mcp-Method`, `MCP-Protocol-Version`értéket, továbbá a
`tools/call`, `Mcp-Name`esetén a(z) értéket is. Az átjáró megőrzi ezeket a fejléceket; az SDK ellenőrzi
őket a JSON-RPC-burkolóval összevetve. A metaadatok a protokoll verzióját, a kliens
képességeit és a kliens adatait tartalmazzák minden **egyes** hívásnál.

## Fontos határok

> [!WARNING]
> A nyilvános karakterláncok: `Bearer local-alice` és `Bearer local-bob` oktatási célú
> azonosítók, nem éles környezetben használható hitelesítési adatok. Bármely helyi felhasználó, aki ismeri őket,
> bármelyik identitásnak kiadhatja magát. Minden figyelő csak loopback interfészre köt, korlátozza a Host értékét,
> és csak a következő `http` Origin-fejléceket fogadja el: `localhost` vagy `127.0.0.1`.
> . Az üres, hibás formátumú és egyéb Origin értékeket elutasítja. Ne tedd közzé és ne
> tunnellezd ezeket a végpontokat.

Az STDIO-folyamat határa biztosítja a rögzített identitást: `local-process`.
Sem a `clientInfo` sem az eszköz argumentuma nem határozza meg az identitást. Egy ismeretlen
HTTP-oktatási hitelesítő adatot az SDK-kezelő meghívása előtt elutasít a rendszer.

Egy kosár a létrehozójához tartozik, öt perc után lejár, és csak engedélyezőlistán szereplő dokumentumkulcsokat tartalmaz.
Más identitás nem használhatja. Gondolj a
`basket_id` értékre úgy, mint egy igénylőjegyre, nem pedig valaki más kosarához tartozó kulcsra: megmondja
a szervernek, hogy melyik kosárra gondolsz, de nem bizonyítja, hogy használhatod is. A
szerver minden hívásnál ellenőrzi, hogy a hívó identitása megegyezik-e a kosár tulajdonosáéval.
`../private.txt`
nem egy megnyitható útvonal: ez egy ismeretlen kulcs. Egy hozzáadás ismétlése nem hoz létre
duplikátumokat. A tár legfeljebb 100 aktív kosarat tárol, és újraindításkor kiürül.

Ez **nem** elosztott perzisztenciaminta: különálló folyamatoknak közös adatbázisra lenne
szükségük atomikus engedélyezéssel és frissítésekkel. A kezelőazonosító létrehozása
nem idempotens; bizonytalan válasz után ne próbáld meg vakon újra.

## A kompatibilitás, a gyorsítótárazás és a hibák megfigyelése

A normál eredmények a következőt tartalmazzák: `resultType: "complete"`. A felderítési/listázási eredmények SDK-gyorsítótárra vonatkozó jelzéseket tesznek közzé; ez a gyakorlat az eszközlistákat
a következő értéken tartja: `ttlMs: 0`,
`cacheScope: "private"`. Nem valósít meg gyorsítótárat, és nem állítja, hogy a gyorsítótár-találatok
elszigeteltek. Soha ne ossz meg hívóspecifikus gyorsítótárazott adatokat csak azért, mert a metódus
neve megegyezik.

A tesztek egy nem támogatott verziót küldenek egy új STDIO-folyamatban, és a következőt várják:
`-32022`, majd egy verzióelutasítás után egy érvényes HTTP-kérést mutatnak be.
A Python-kliens emellett közvetlenül is bemutatja ezt a csak olvasási célú helyreállítást.
A TypeScript automatikus egyeztetése csak a következőt engedélyezi: `2026-07-28`; a C# rögzíti ezt a verziót.
Egyik sem vált vissza észrevétlenül örökölt kézfogásra.

Ugyanezek a tesztek ellenőrzik az eszközök stabil sorrendjét, a hiányzó metaadatokat, (`-32602`),
az egymásnak ellentmondó, névvel ellátott fejléceket (`-32020`), a privát tulajdonjogot, a nem engedélyezett dokumentum-
kulcsokat, az ismételt hozzáadásokat és a tényleges SDK-kliensek HTTP-metaadatait. Egy
átlátszó teszt-rögzítő a valódi SDK-szerverekhez továbbít; nem
helyettesít egy MCP-szervert próbaverzióval. Az elkülönített, darabolt kérések közvetlenül, a rögzítő megkerülésével
haladnak át az átjárón. A kérés pufferelésekor a TypeScript-
átjáró eltávolítja a bejövő keretezési fejléceket, így `fetch` a következő ugrásnál újrakeretez.

## Az Inspector és a források eredete

Használd a nyelvi README Inspector 2.18.0-s parancsait. Kifejezetten a modern módot
válaszd: az Inspector alapértelmezése az örökölt mód. `tools/list` a következőt kell mutatnia:
`create_basket` és `add_document`; `tools/call create_basket` kezelőazonosítót ad vissza.
Az Inspector parancs új STDIO-folyamatot indít, ezért a kezelőazonosító nem marad meg
külön CLI-hívások között. Ehhez az adatfolyamhoz használd az SDK-klienst vagy a teszteket.

Dokumentált API-források:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` és
  `src/mcp/server/mcpserver/server.py`
  ([kiadási](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([forrás](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([forrás](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Lásd a [verziókezelési szabályokat](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
és az [elavult funkciók nyilvántartását](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
A rögzített futtatások és korlátozások a következőben találhatók: [migrációs jelentés](../../working/mcp-2026-07-28-migration.md).

## Mi következik?

Folytasd a következővel: [több fordulós felhasználói bevitel](../18-multi-round-trip/README.md),
térj vissza a [modul tanulási útvonalához](../README.md#your-learning-path), vagy tanulmányozd a
[közvetlen szolgáltatóklienseket](../03-llm-client/README.md) a modellintegrációhoz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->