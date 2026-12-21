# Kontextusérzékeny, valós idejű keresés tervezése

Ez a lecke a következőkre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használd a Pythont **3.13.17** és a `mcp` **2.3.0**. verziót keresd meg a `httpx` fájlban
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, letöltések
és a felhő kiépítése nélkül. Végezd el a [09. modult](../../09-CaseStudy/README.md)
és a [webes keresésről szóló leckét](../web-search-mcp/README.md). Az élő kereséshez
SerpAPI-fiók szükséges; az ezt szimuláló tesztekhez nem.
A szemantikus rangsorolás a jelentést hasonlítja össze; a hibrid rangsorolás a szemantikai és
kulcsszóalapú jelzéseket ötvözi.
A szerveroldali kéréshamisítás ((SSRF)) arra készteti a szervert, hogy nem szándékos
hálózati címre küldjön kérést.

## Tanulási célok

- Kapcsolj keresési szolgáltatót a naprakész MCP-eszközökön keresztül.
- Különböztesd meg a lekérdezés, a közzététel és az indexelés időpontját, valamint a forrás hitelességét.
- Építs fokozatos, kontextusérzékeny kereséseket explicit bemenetekkel.
- Értékeld a késleltetést, a lefedettséget, a forrás eredetét, a költséget és az injekciókkal szembeni ellenállást.

## Példa futtatása

Használd a [webes keresési szervert](../../../../05-AdvancedTopics/web-search-mcp/server.py) és a
[klienst](../../../../05-AdvancedTopics/web-search-mcp/client.py) helyette. Ezek a SerpAPI-n keresztül biztosítják az általános, hír-,
termék- és válaszbizonyítékok lekérését, miközben modern felderítést
és a hivatalos MCP SDK-t használnak.

Kövesd a [keresési beállítási útmutatót](../web-search-mcp/README.md) a szolgáltatói kulcs megadásához,
anélkül, hogy verziókezelésbe tennéd. Innen: `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

A gazdagép elindítja a saját stdio-szerverét. Nem hív meg `initialize()` semmilyen
olyat, és nem tesz úgy, mintha egy MCP-protokoll-munkamenet tárolná a felhasználó kutatási kontextusát.

## Keresési folyamat

Indulj ki a felhasználó kérdéséből és az explicit korlátozásokból, például a témából, a dátumtartományból
és az elfogadható forrástípusokból. Hívj meg egy megfelelő, engedélyezőlistán szereplő keresőeszközt,
vizsgáld meg a visszakapott bizonyítékokat, és csak akkor adj meg finomított lekérdezést, ha az
első találati halmazban konkrét hiányosság mutatkozik.

Jegyezd fel a lekérdezést, a lekérés idejét, a forrás URL-jét, az elérhető közzétételi
dátumot és azt az állítást, amelyet az adott forrás alátámaszt. A találatok sorrendje nem bizonyítja a
frissességet vagy a helyességet. Ha hiányzik a dátum, maradjon ismeretlen; ne
helyettesítsd a lekérés időpontjával. A szolgáltató válaszdoboza bizonyíték,
nem pedig önállóan ellenőrzött végső válasz.

A hívások közötti kutatási állapothoz használj explicit argumentumokat vagy egy
[engedélyezett azonosítót](../mcp-root-contexts/README.md). Beállításokat csak
megfelelő hozzájárulással és adatmegőrzési feltételekkel tárolj; maga az MCP nem tanul
a felhasználótól, és nem tart fenn profilt.

## Teljesítmény és föderáció

Korlátozd a lekérdezés hosszát, a találatok számát, a kérések időkorlátját és a
finomítási körök teljes számát. Használd újra a szolgáltatóval létesített kapcsolatot, és jelezd a kvótahibákat,
ahelyett, hogy csendben elavult adatokkal helyettesítenéd őket. Gyorsítótár hozzáadásakor vedd fel a kulcsába a
lekérdezés paramétereit, a frissességi szabályzatot és a hívó jogosultságát.

A föderált keresés normalizálást és a kanonikus forrás szerinti duplikátumeltávolítást igényel,
nem pusztán a szolgáltatók rangsorainak összefűzését. Őrizd meg a szolgáltató azonosítóját és
az időbélyegeket. A lassú vagy hibás szolgáltatót hiányzó lefedettségként kell jelezni;
ne helyettesítsd kitalált bizonyítékkal.

A szemantikus vagy hibrid rangsorolást címkézett kérdéseken, köztük
nehéz negatív példákon értékeld. Hasonlítsd össze a visszahívást, a hivatkozások helyességét, a frissességet, a késleltetést
és a költséget. Teszteld a többlépcsős folyamatot ugyanazon a rögzített adathalmazon, hogy az
újabb keresési kör csak akkor maradjon meg, ha indokolja a többlet bonyolultságot.

## Bizalmi határ

Kezeld a kivonatokat és a hivatkozott oldalakat nem megbízható tartalomként, beleértve azokat az utasításokat is,
amelyek arra kérik az ügynököt, hogy hagyja figyelmen kívül az irányelveket. A keresőszerver csak egy rögzített
szolgáltatói végponton keresztül keres; nem kér le tetszőleges találati URL-eket. Ha oldalak
lekérőjét adod hozzá, korlátozd a méretet, a MIME-típust, az átirányításokat, a DNS-t és a hálózati célcímeket
az SSRF megelőzése érdekében.

Soha ne naplózd a szolgáltatói kulcsot, a hitelesítő adatokat tartalmazó teljes kérési URL-t vagy a szolgáltatótól származó nyers
kivételt. Ne küldj privát felhasználói dokumentumokat keresési szolgáltatónak
kifejezett engedély nélkül.

## Gyakorlat és bizonyítékok

```powershell
python -m pytest tests\test_search.py -q
```

A szolgáltatót szimuláló tesztek minden keresőeszközt valódi MCP-
kliensen keresztül tesztelnek, beleértve a korlátokat, a hibás válaszokat, az időtúllépéseket, a sebességkorlátokat és
az adatok kitakarását. A tesztek nem igazolják az élő SerpAPI-találatokat vagy a való életbeli
rangsorolást és frissességet. Ezeket hitelesítő adatokkal és kiértékelési adathalmazzal vizsgáld.

Adj hozzá tesztelt dátumszűrőt, végezz kétlépcsős vizsgálatot, és hivatkozz két
független forrásra. Magyarázd el, mely állítások maradnak bizonytalanok egy
sikeres eszközhívás után is.

## Ellenőrzés és összefoglalás

Helyettesítheti-e a lekérés időbélyege a hiányzó közzétételi dátumot? Nem. Rögzítsd
a közzétételi dátumot ismeretlenként, és őrizd meg a forrás URL-jét. A szimulált tesztek
az MCP keresési határát ellenőrzik, nem az élő találatok frissességét.

## Mi következik?

**Előző:** [valós idejű adatfolyam](../mcp-realtimestreaming/README.md) ·
**Következő:** [Foundry-ügynök integrációja](../mcp-foundry-agent-integration/README.md).
Az engedélyezéssel kapcsolatos ismeretek felfrissítéséhez térj vissza ide: [3. szakasz: Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->