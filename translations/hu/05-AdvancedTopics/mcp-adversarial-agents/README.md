# Ellenséges többügynökös érvelés MCP-vel

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használja a Pythont **3.13.17**, `mcp` **2.3.0**, és `openai` **3.44.0**, rögzítse a
[requirements.txt fájlban](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, a letöltések
és a felhő-erőforrások kiépítésének ideje nélkül. Végezze el a(z) [09. modult](../../09-CaseStudy/README.md)
és készítse elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
Itt az „ellenséges” azt jelenti, hogy az ügynökök szándékosan mérlegelik az ellentétes érveket;
ez nem ad nekik engedélyt az eszközök védelmi korlátainak megkerülésére.
Az alapérték egy összehasonlítási módszer, például ugyanazokra a kérdésekre adott válaszok
egyetlen ügynökkel; ehhez viszonyítva értékeli a vitát.

## Tanulási célok

- Adjon az egymástól független ügynököknek ellentétes érvelési szerepeket a közös MCP-bizonyíték alapján.
- Őrizze meg az eredetinformációkat, miközben külön tartja az egyes ügynökök beszélgetéseit.
- Adjon hozzá egy korlátozott bírói lépést, amely jelzi a bizonytalanságot.
- Különböztesse meg a vita során kialakult egyetértést a helyességtől, és központilag érvényesítse az eszközhasználati szabályokat.

## A példa áttekintése

A [vita függvénye](../../../../05-AdvancedTopics/samples/debate.py) az aktuális szolgáltatói SDK-t és egy
hivatalos MCP `Client`kiszolgálót használ. Ugyanazt a csak olvasható bizonyítékot szerzi be ezen keresztül
`route_query`, majd továbbítja két egymástól független Responses-hívásnak:

| Szerep | Utasítás |
| --- | --- |
| A mellett | Érveljen az állítás mellett, a forrásra és a bizonytalanságra hivatkozva |
| Ellene | Érveljen az állítás ellen, ugyanazokat a bizonyítékokat felhasználva |
| Bíró | Vesse össze mindkét érvet a bizonyítékokkal; az egyetértés nem bizonyíték |

`asyncio.TaskGroup` korlátozza a két párhuzamos érvelési feladatot, és megszakítja a
testvérfeladatot, ha az egyik meghiúsul. Az eredményeket egy harmadik, külön szolgáltatói hívás bírálja el.
Mindkét érv kimenete legfeljebb 400 token lehet; a bíróé legfeljebb 500 token.
Nincs rekurzív ügynöklétrehozás vagy korlátlan vitaciklus.

A bizonyíték az
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)fájlban található kifejezetten szintetikus tesztadatból származik. Ezt nem tünteti fel
élő időjárásként, és nem használja fel szolgáltatói hiba esetén helyettesítőként. Élő kutatási
feladathoz szándékosan cserélje le a
[tesztelt keresőkiszolgálóra](../web-search-mcp/README.md), az URL-ek és dátumok megőrzésével.

## Futtatás és tesztelés

A(z) `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

A teszt meghívja a(z) `debate` függvényt egy tényleges, modern MCP-klienssel és egy szimulált
szolgáltatóval. Ellenőrzi a közös bizonyítékot, az ellentétes szerepeket, a különálló hívásokat,
a bíró bemenetét, a kimeneti korlátokat és a hibakezelést. A
[Foundry-híd](../mcp-foundry-agent-integration/README.md) biztosítja az
élő gazdaalkalmazás telepítési és hitelesítőadat-kezelési mintáját.

A vitának a gazdaalkalmazásból való meghívásához adja át a konfigurált szolgáltatói klienst,
`Client(..., mode="2026-07-28")`, a telepítés nevét és egy korlátozott terjedelmű állítást.
A szolgáltatói hitelesítő adatokat tartsa távol a promptoktól és az eszközargumentumoktól.
A helyi tesztek nem vizsgálnak élő modellvitákat, és nem igazolják a minőség
javulását vagy a felhőszámlázás viselkedését. Ezek értékeléséhez hitelesítő adatokra
és értékelési adatkészletre van szükség.

## Korlátok és biztonság

Két ügynök is osztozhat ugyanazon a téves előfeltevésen. A bíró a bizonyítékok helyett a gördülékeny megfogalmazást
részesítheti előnyben. Értékelje a módszert egy együgynökös alapértékhez viszonyítva, ismert válaszú kérdésekkel,
a hivatkozások ellenőrzésével és emberi felülvizsgálattal. Mérje a többletkésleltetést és a költséget
a hibaarány mellett is.

Az eszközökhöz való hozzáférés továbbra is a gazda/kiszolgálójának szabályzatán múlik. Az ellentétes szerepek nem adnak
engedélyt kód futtatására, privát erőforrások böngészésére vagy a jóváhagyások megkerülésére.
Ez a példa szándékosan nem tesz elérhetővé tetszőleges kódvégrehajtó eszközt.
A lekért szöveg továbbra is nem megbízható adat marad, még akkor is, ha mindkét ügynök idézi.

Az MCP-ben nincs olyan protokoll-munkamenet, amely automatikusan megosztaná az ügynökök előzményeit. Ez a
függvény különálló szolgáltatói hívásoknak küld egy kifejezett bizonyítékcsomagot.
Ha elmenti a vita eredményeit, a hivatkozásokat kösse a hitelesített felhasználóhoz,
korlátozza a megőrzési időt, és újbóli olvasáskor végezze el ismét a jogosultság-ellenőrzést.

## Gyakorlat

Állítson össze egy kis értékelési adatkészletet kétértelmű és hamis állításokkal. Hasonlítsa össze
az együgynökös, a vitán alapuló és az ember által felülvizsgált eredményeket. Adjon hozzá egy szolgáltatói hibát szimuláló esetet,
és ellenőrizze, hogy az alkalmazás a hiba jelentésével reagál-e, ahelyett, hogy kitalálna egy
érvet vagy konszenzust hirdetne.

## Ellenőrzés és összefoglalás

Ha mindkét ügynök egyetért, bizonyítottnak tekinthető az állítás? Nem. Osztozhatnak téves előfeltevésen
vagy félrevezető bizonyítékon. Ellenőrizze önállóan a forrásokat, és vesse össze a vitát
egy alapértékkel; a gazdagép továbbra is ugyanazokat az eszközengedélyeket érvényesíti.

## Mi következik?

**Előző:** [protokollfunkciók](../mcp-protocol-features/README.md) ·
**Következő:** térjen vissza a [haladó témák jegyzékéhez](../README.md) egy másik téma kiválasztásához.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->