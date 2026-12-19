# MCP-eszközkérések útválasztása

Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használd a Python **3.13.17** és `mcp` **2.3.0** a modul
[követelményfájljából](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, a letöltések
és a felhő-erőforrások kiépítésének ideje nélkül. Végezd el a [09. modult](../../09-CaseStudy/README.md)
és készítsd elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
Az útválasztás választja ki, melyik cél kezeli a kérést.
A visszanyomás lassítja vagy elutasítja az új munkát, amikor egy szolgáltatás eléri a kapacitását.
Egy idempotens művelet megismételhető anélkül, hogy további hatást okozna.

## Tanulási célok

- Valósíts meg tartalomalapú útválasztást ismert szolgáltatásokhoz.
- Különböztesd meg az alkalmazásszintű útválasztást a HTTP-metódus/neve szerinti útválasztástól.
- Tervezd meg a terheléselosztást határidőkkel, állapotellenőrzésekkel és visszanyomással.
- Az engedélyezést még a háttérszolgáltatás kiválasztása előtt végezd el.

## Futtasd a példát

A [haladó szerver](../../../../05-AdvancedTopics/samples/advanced_server.py) teszi elérhetővé az
`route_query` eszközt a hivatalos MCP SDK-n keresztül. A témákat felsoroló enum választja ki
a két ismert háttérszolgáltatás egyikét, `weather` vagy `security`, és szöveget, valamint
egy forrásazonosítót ad vissza. A nem támogatott célok sémavalidációs hibát eredményeznek.

A `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

kliens kiírja a protokollfelderítés eredményét és a tesztadatként használt dokumentumokat; nem
hívja meg `route_query`az eszközt. A teszt meghívja ezt az eszközt a következővel: `security` és ellenőrzi, hogy
az eredmény `source` értéke `security`; azt is ellenőrzi, hogy egy tetszőleges URL
elutasítva legyen. A pytest sikeres/sikertelen összesítése várható. Ha `mcp` nem importálható,
aktiváld a környezetet a [modul beállítási útmutatója szerint](../README.md#run-and-validate).

A [Foundry-híd](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
bemutatja, hogy egy modell kiválasztja ezt az eszközt, kifejezett engedélylistával és jóváhagyással
mielőtt a gazdagép végrehajtja a hívást. A modell nem adhat meg tetszőleges
cél-URL-t, és nem módosíthatja az engedélyezett eszközök körét.

## Útválasztási rétegek

| Réteg | Felelősség |
| --- | --- |
| MCP HTTP-átvitel | Párosítsa a(z) `Mcp-Method`/`Mcp-Name` művelettel |
| Alkalmazásszintű szabályzat | A személyazonosság, az engedélyek, a bemenetek és a célok ellenőrzése |
| Tartalomalapú útválasztó | A kért témához alkalmas háttérszolgáltatás kiválasztása |
| Terheléselosztó | Egy egészséges replika kiválasztása az engedélyezett háttérszolgáltatások közül |
| Szolgáltató kliens | A kérések korlátozása; szolgáltatásspecifikus hitelesítő adatok használata |

Az útválasztási fejlécek nem igazolják a személyazonosságot. Ne használd a modell által generált fejléceket
a szabályzat megkerülésére. A téma vagy a dokumentum neve a kontextust választja ki, nem a jogosultságokat.

## Biztonságos skálázás

Modellalapú osztályozó bevezetése előtt használj kifejezett útválasztási szabályokat.
Mérd az osztályozó hibaarányát, késleltetését és költségét címkézett lekérdezések alapján. Ha egy
osztályozó nem tud magabiztosan választani, adj vissza egyértelműen nem támogatott kérést,
vagy kérj pontosítást egy
[többfordulós kérésen (MRTR)](../mcp-protocol-features/README.md)keresztül. Egy
MRTR esetén a szerver bemenetet kér, a kliens pedig a válasszal újrapróbálkozik.
Ne küldj észrevétlenül bizalmas adatokat másik szolgáltatóhoz.

Egy engedélyezett háttérszolgáltatáson belül a kiegyensúlyozáshoz használd a mért várólista-mélységet, késleltetést és állapotot.
Korlátozd a párhuzamosságot és az újrapróbálkozásokat; külső
mellékhatásokkal járó eszközhívásnál feladatátvétel előtt biztosítani kell az idempotenciát. A megszakítóköröknek a
nem elérhető szolgáltatást kell jelezniük, nem pedig kitalált eredményeket visszaadniuk.

Az MCP már nem biztosít protokoll-munkamenetet a kapcsolataffinitáshoz. A szükséges
hívások közötti állapotot tárold egy engedélyezett, megosztott háttérszolgáltatásban, és adj át egy
[a szerver által létrehozott azonosítót](../mcp-root-contexts/README.md). A felfedezés és az eszközök
katalógusa nem változhat kapcsolatonként.

## Gyakorlás

Adj hozzá egy harmadik, engedélyezési listán szereplő témát, majd teszteld az útvonalát és egy
tetszőleges URL elutasítását. Tervezz meg egy kétreplikás háttérszolgáltatást, és határozd meg a határidejét,
a párhuzamossági korlátját, az állapotszabályzatát és az újrapróbálkozási szabályait. A helyi példa nem
méri a terhelést, és nem teszteli az elosztott feladatátvételt; mielőtt ezekre hagyatkoznál, teszteld őket a
telepítési környezetedben.

## Ellenőrzés és összefoglalás

Kiválaszthat a modell tetszőleges háttérszolgáltatás-URL-t ebben a példában? Nem. Az eszköz
csak a `weather` és a `security` témákat fogadja el. Az útválasztás a szabályzat ellenőrzése után választja ki a célt; maga az útválasztási döntés nem jelent engedélyezést.
A cél kiválasztása önmagában nem engedélyezés.

## Mi következik?

**Előző:** [kifejezett kontextus](../mcp-root-contexts/README.md) ·
**Következő:** [modell közvetlen meghívása](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->