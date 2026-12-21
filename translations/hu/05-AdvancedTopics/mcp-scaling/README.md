# MCP-alkalmazás skálázása állapotmentesen

Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A futtatható példák Pythonban készültek **3.13.17**, `mcp` **2.3.0**, és a modul
[rögzített függőségeit használják](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a telepítés, a letöltések
és a felhőinfrastruktúra beállítása nélkül. Végezze el a [09. modult](../../09-CaseStudy/README.md)
és készítse elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
A skálázás erőforrások vagy szolgáltatáspéldányok hozzáadásával növeli a kapacitást (replikák).
Például a p95 késleltetés az a válaszidő, amelyen belül a mért kérések 95%-a
teljesült.
Élettartam (TTL) az az időtartam, ameddig egy gyorsítótárazott eredmény újra felhasználható.
Egy idempotens művelet többször is végrehajtható anélkül, hogy további hatást okozna.
Kiszolgáló által küldött események (SSE) HTTP-n keresztül továbbítják a kiszolgáló eseményeit. A JSON-RPC a
kérésekhez és válaszokhoz használt üzenetformátum.

## Tanulási célok

- Skálázza a replikákat anélkül, hogy az MCP-kapcsolat állapotára támaszkodna.
- Korlátozza a CPU- és I/O-terhelést, a párhuzamosságot és a szolgáltatói költségeket.
- Használjon gyorsítótárazási útmutatásokat a jogosultsági határok átlépése nélkül.
- Tervezze meg a hibakezelést, és mérje az áteresztőképességet, valamint a farokkésleltetést.

## Induljon ki a tényleges protokollból

Használja a [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Ez egy aritmetikai
eszközt tesz elérhetővé, Streamable HTTP-t használ, és
csak a loopback interfészhez kötődik, Host- és Origin-ellenőrzéssel.

A következőből `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

A kiszolgáló a következő címen figyel: `http://127.0.0.1:8000` és futva marad, amíg meg nem nyomja a
Ctrl+C billentyűkombinációt. Önmagában az, hogy egy folyamat fut, nem bizonyítja a skálázhatóságot. Ha a
port már foglalt, állítsa le a másik helyi szolgáltatást, vagy válasszon szabad portot a példa
egy másolatában, mielőtt újra próbálkozna.

Ez egy nyilvános adatokkal működő **helyi tesztpélda,**, nem hitelesített telepítés.
Védett munkaterhelések esetén induljon ki a
[OAuth-példából](../mcp-oauth2-demo/README.md) és a
[biztonsági követelményekből](../mcp-security/README.md) mielőtt elérhetővé tesz egy szolgáltatást.

## Horizontális és vertikális skálázás

Minden aktuális kérés tartalmazza a protokollverziót és a kliens képességeit;
nincs inicializálási kézfogás vagy `Mcp-Session-Id`. Az állapotmentes
replikák egymástól független kéréseket is kiszolgálhatnak. A felfedezés nem hoz létre ragadós munkameneteket,
és a katalóguslisták nem változnak a kapcsolattól függően.

Az alkalmazás állapotát jogosult, megosztott szolgáltatásban tárolja, amelyre
kifejezetten a kiszolgáló által létrehozott azonosítók hivatkoznak. A
[kontextuspélda](../../../../05-AdvancedTopics/samples/advanced_server.py) szándékosan egyetlen folyamatban tárolja a
rövid élettartamú azonosítókat: a tulajdonjogot és a lejáratot szemlélteti,
**nem pedig** egy elosztott tárolót. Ha terheléselosztó mögé helyezi anélkül, hogy
lecserélné ezt a tárolót, a más replikákon lévő azonosítók nem lesznek elérhetők.

Vertikális skálázáskor használja újra a szolgáltatói kapcsolatokat, tegye az I/O-műveleteket megszakításérzékennyé,
kerülje az eseményhurkot blokkoló műveleteket, és korlátozza az egy hívásra jutó munkát. A keresőkiszolgáló
újra felhasznál egy HTTP-klienst; `stream_observations` csak 1–10 rekordot fogad el.
CPU-igényes műveletekhez használjon korlátozott méretű feldolgozói készletet ahelyett, hogy korlátlan számú
feladatot hozna létre.

## Gyorsítótárazás

A felfedezési eredmények, a listák és az erőforrás-olvasások tartalmazzák a `ttlMs` és a `cacheScope`.
Tartsa tiszteletben a nulla TTL-t, valamint a nyilvános és a privát gyorsítótár-adatok közötti különbséget.
A védett tartalmak gyorsítótárkulcsainak tartalmazniuk kell a jogosultsági kontextust és
a releváns paramétereket; önmagában egy közös URI nem elegendő.

Rendezze stabil sorrendbe az eszközöket, és tudatosan érvénytelenítse a gyorsítótárazott adatokat.
Soha ne gyorsítótárazza az upstream időtúllépést vagy a jogosultsági hibát üres,
sikeres eredményként. Tartsa tiszteletben a szolgáltató adatainak frissességére és licencelésére vonatkozó korlátozásokat.

## Megbízhatóság és megfigyelhetőség

Állítson be végpontok közötti határidőket és szolgáltatónkénti időtúllépéseket. Korlátozza az újrapróbálkozásokat, szükség esetén adjon hozzá véletlen
eltérést, és újrapróbálkozáskor követelje meg az alkalmazás idempotenciáját a mellékhatásokkal járó
műveleteknél. A kapcsolat megszakadása nem bizonyítja, hogy a művelet nem futott le.
Az SSE-eseményazonosítók és az `Last-Event-ID` újraküldés nem része az aktuális
átviteli módnak; küldje el újra a megfelelő kérést új JSON-RPC-azonosítóval.

Mérje a kérések gyakoriságát, a hibaarányt, a várakozási sor mélységét, az erőforrás-használatot, valamint a p50/p95/p99
késleltetést. A telemetria ne tartalmazzon tokeneket vagy privát eszközadatokat. Különítse el a
kapacitásfelvételi hibákat, a szolgáltatói hibákat és a protokollhibákat.

## Ellenőrzés és bizonyítékok

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Ezek funkcionális ellenőrzések, nem kapacitást mérő teljesítménytesztek. Tervezzen terhelési tesztet
rögzített munkaterheléssel, párhuzamossági korláttal, célkésleltetéssel és hibakerettel.
Futtassa két védett replikán és egy megosztott kontextustárolón. A helyi
ellenőrzések nem bizonyítják az elosztott terhelhetőséget, az automatikus skálázást vagy a felhőbeli feladatátvételt; ezekhez
kiépített telepítésre és mérésekre van szükség.

## Ellenőrzés és összefoglalás

Biztonságosan megoszthatja-e két replika a példa kontextusazonosítóit változtatás nélkül? Nem.
Az azonosítók egyetlen folyamatban tárolódnak. Több replikát használó telepítéshez
jogosult megosztott tárolóra, minden használatkor végzett ellenőrzésekre és mért kapacitásra van szükség, nem pedig arra a
feltételezésre, hogy a funkcionális tesztek igazolják az áteresztőképességi célt.

## Mi következik?

**Előző:** [modell közvetlen meghívása](../mcp-sampling/README.md) ·
**Következő:** [biztonság](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->