# Multimodális MCP-tartalom visszaadása

Ez a lecke a [2026-07-28-as MCP-specifikációt](https://modelcontextprotocol.io/specification/2026-07-28).
Használj Pythont **3.13.17** és `mcp` **2.3.0**, a következő verziókat rögzítsd a
[requirements.txt fájlban](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítást, a letöltéseket
és a felhő-erőforrások kiépítését nem számítva. Végezd el a [09. modult](../../09-CaseStudy/README.md),
majd készítsd elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
A multimodális tartalom különböző formátumokat, például szöveget, képeket és hangot egyesít.
A MIME-típus egy tartalomformátumot azonosít, például `image/png`.
A szerveroldali kéréshamisítás ((SSRF)) arra készteti a szervert, hogy egy nem kívánt
hálózati célállomást kérjen le.
Az impulzuskód-moduláció ((PCM)) a hangot digitális minták sorozataként reprezentálja.

## Tanulási célok

- kép/és hangtovábbítás megkülönböztetése a modell általi elemzéstől vagy generálástól.
- Több, különböző típusú tartalomblokk visszaadása egyetlen eszközből.
- A MIME-típusok megőrzése, valamint a hasznos adatok méretének és eredetének ellenőrzése.
- Akadálymentes szöveges alternatíva kialakítása nem szöveges kimenethez.

## A példa futtatása

A `media_preview` eszköz a [advanced_server.py fájlban](../../../../05-AdvancedTopics/samples/advanced_server.py)
valódi `CallToolResult` eredményt ad vissza, amely szöveget, egy base64-kódolású PNG-t és
egy rövid PCM WAV-fájlt tartalmaz. Az SDK szerializálja a(z) `mimeType` és a kötelező
`resultType: "complete"` mezőt.

A média kifejezetten **szintetikus**: egypixeles képből és 0,1 másodpercnyi
csendből áll. Nem állítjuk, hogy ez képfelismerés, beszédfelismerés vagy élő
szolgáltatói generálás lenne. A kísérő szöveg pontosan leírja, mit kaptunk vissza.

A(z) `05-AdvancedTopics`fájlból futtasd a következőt:

```powershell
python -m pytest tests\test_advanced.py -q
```

A hivatalos SDK kliens meghívja az eszközt; a teszt dekódolja a visszakapott képet
és WAV-fájlt, ellenőrzi a PNG-aláírást, és beolvassa a hangkeretek számát. A szerver
interaktív kipróbálásához állítsd be úgy az MCP-gazdagépet, hogy indítsa el a következőt:
`samples\advanced_server.py` ugyanazzal a Python-környezettel.
A pytest sikeres/és sikertelen tesztjeinek összesítésére számíts; a sikeres teszt megerősíti, hogy ez a tesztfixture
hasznos adatai megfelelőek, de nem azt, hogy egy modell értelmezi őket. Ha a(z) `mcp` nem importálható,
aktiváld a környezetet a [modul beállításáról szóló](../README.md#run-and-validate).

## Elemzési és generálási határok

Az MCP-tartalomblokkok típusozott adatokat továbbítanak. Egy szolgáltatónak ettől még el kell végeznie a képelemzést,
az átírást vagy a szintézist. Olyan beállított telepítést használj, amely
támogatja a modalitást és annak dokumentált API-ját. Ne feltételezd, hogy bármelyik chat- vagy
Responses-modell támogatja a hang- vagy képgenerálást.

A(z) [közvetlen szolgáltatóról szóló lecke](../mcp-sampling/README.md) bemutatja a hitelesítő adatok elkülönítését
és a szolgáltató injektálását egy tesztelt szöveggeneráló eszközzel. Média-szolgáltató hozzáadásakor is tartsd be
ezeket a határokat: teszteld a pontos kérésformátumot, a
modell/telepítésének képességeit, a válasz átalakítását és a hibakezelést. A helyi
példa nem tesztel élő kép- vagy hangelemzést és -generálást; ezekhez
beállított szolgáltató szükséges.

## Biztonság és használhatóság

Vedd engedélyezési listára a támogatott MIME-típusokat, és dekódold, majd/ellenőrizd a hasznos adatokat feldolgozás előtt.
Korlátozd a kódolt méretet, a dekódolt képméreteket, a hang időtartamát és a szolgáltatói
költségeket. Ne tölts be tetszőleges útvonalakat, és ne kövesd a modell által megadott média-URL-eket
engedélyezés és SSRF-védelem nélkül. Vizsgáld át a nem megbízható kodekeket, vagy különítsd el őket az elvárásoknak
és a telepítésednek megfelelően.

A beágyazott szöveget és az átírt beszédet kezeld nem megbízható bemenetként. Tartalmazhatnak
utasításokat, de ezek nem írják felül az alkalmazás szabályait.
Ne szerepeltess bizalmas médiát a naplókban, és kérj hozzájárulást, mielőtt külső szolgáltatónak
küldöd. Adj vissza érdemi szöveges alternatívát, és őrizd meg a forrás
megjelölését és az időbélyegeket, ha alkalmazható.

## Feladat

Cseréld le a szintetikus képet egy engedélyezési listán szereplő helyi tesztfájlra. Adj hozzá méretkorlátot, valamint teszteket érvénytelen
hasznos adatra és MIME-típusra. Ezután tervezz egy szolgáltatóra épülő átíróeszközt, amelynél kifejezetten meghatározod
az adatmegőrzési és jóváhagyási
követelményeket; ne jelentsd ellenőrzöttnek, amíg nem tesztelted az élő API-val.

## Ellenőrzés és összefoglaló

Azt jelenti-e egy PNG-tartalomblokk fogadása, hogy a modell értelmezte a képet? Nem.
Az MCP továbbítja a típusozott tartalmat; az elemzést egy külön modell vagy szolgáltató végzi.
A tesztfixture egyetlen szintetikus pixelt, csendet és egy ezeket leíró
szöveges alternatívát tartalmaz.

## Mi következik?

**Előző:** [integráció](../mcp-integration/README.md) ·
**Következő:** [kifejezett kontextus](../mcp-root-contexts/README.md).
Az engedélyezés átismétléséhez térj vissza a [3. szakasz OAuth-leckéjéhez](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->