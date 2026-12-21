# Modell közvetlen meghívása

Ez a lecke a következőkre vonatkozik: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használjon Pythont **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, és
`azure-identity` **1.27.1**, a requirements.txt fájlban rögzített [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, letöltések
és a felhő-erőforrások üzembe helyezése nélkül. Végezze el a [09. modult](../../09-CaseStudy/README.md)
és készítse elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
A modell szolgáltatója biztosítja azt a szolgáltatást, amely modellválaszokat generál.
Az itt használt szolgáltatói felület a Responses API, amelyen keresztül generálást kérünk.

## Tanulási célok

- Válasszon generálási paramétereket kinyeréshez, magyarázathoz és ötleteléshez.
- Korlátozza a bemenet méretét, a kimenet méretét, a késleltetést és a költségeket.
- Az elavult MCP Sampling helyett közvetlenül egy szolgáltatóval integrálja a megoldást.
- Különítse el a reprodukálhatósági célokat azoktól a garanciáktól, amelyeket egy modellszolgáltatás nem nyújt.
- Az emberi jóváhagyást és a szolgáltatói hitelesítő adatokat tartsa távol a nem megbízható modellbemenettől.

## Architektúra

A [generálási kiszolgáló](../../../../05-AdvancedTopics/samples/generation_server.py) egy eszközt tesz elérhetővé a `generate`
hivatalos MCP SDK-n keresztül. A beállított Microsoft Foundry
modelltelepítést hívja meg az OpenAI-kompatibilis Responses API-n keresztül. Az MCP továbbítja
az eszközkérést és az eredményt; nem választja ki és nem futtatja a modellt.

| Feladat | Gondolkodási erőfeszítés | Kimeneti tokenek maximális száma |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Ezek alkalmazásszintű előbeállítások, nem MCP-mezők és nem minden modell által támogatott
paraméterek. Ez a példa GPT-5 gondolkodási erőfeszítést használ a Responses API-n keresztül;
olyan telepítést válasszon, amely mindkettőt támogatja. A nagyobb erőfeszítés növelheti a késleltetést és a
gondolkodási tokenek felhasználását. A `max_output_tokens` korlát a gondolkodási és a
látható kimenetet is magában foglalja, ezért a válasz hiányos lehet, ha a keret túl kicsi.
A nem támogatott paraméterek használata hibát kell hogy jelezzen; ne próbálkozzon észrevétlenül egy másik
modellel, és ne távolítsa el a korlátozásokat.

A gondolkodási erőfeszítés azt szabályozza, mennyit gondolkodik a modell; ez nem véletlenszerűségi
szabályozó, és **nem garantál determinisztikus kimenetet**. A szolgáltató verziója
a módosítások, az infrastruktúra és a nem determinisztikus műveletek megváltoztathatják a válaszokat.
Ha lehetséges, rögzítse a telepítés verzióját, jegyezze fel az értékelés bemeneteit és a szolgáltató
azonosítóit, és a minőségi mutatókat hasonlítsa össze a bájtról bájtra történő
reprodukálhatóság ígérete helyett.

## Futtatás a saját telepítéssel

A beállított modell meghívása költségekkel járhat; használjon engedélyezett telepítést
és tartsa be a költségkeretet.

A következőből: `05-AdvancedTopics`, telepítse a rögzített követelményeket, jelentkezzen be a következővel:
`az login`, és állítsa be a végpontot, valamint **a tényleges telepítés nevét**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

A végpontnak HTTPS-t kell használnia, és a következőre kell végződnie: `/openai/v1/`. `DefaultAzureCredential`
tokent kér a Foundry szolgáltatáshoz; az eszköz argumentumaiba nem kerül API-kulcs vagy felhasználói hozzáférési token.
Csak a modell meghívásához szükséges szerepkört adja meg.
Futtassa ezt az stdio-folyamatot egy MCP-gazdagépről, vagy állítsa be úgy a gazdagépet, hogy elindítsa azt.
Ne küldjön hitelesítő adatokat vagy személyes adatokat tartalmazó, szabad formájú promptokat.

A kiszolgáló ellenőrzi a bemenet hosszát és a feladat enumértékét, explicit
telepítést és korlátozott előbeállítást továbbít, továbbá elutasítja a hiányos vagy üres szolgáltatói
válaszokat. A szolgáltatói hibák hamis válasz helyett MCP-eszközhibává alakulnak.
A fizetős műveletek automatikus újrapróbálkozásának bevezetése előtt tekintse át a hiba- és újrapróbálkozási
szabályzatot.

## Tesztelés felhőhozzáférés nélkül

```powershell
python -m pytest tests\test_providers.py -q
```

A tesztek egy ál-szolgáltatót használnak, és ellenőrzik a tényleges SDK-kérés paramétereit,
a hiányos válaszok kezelését és a hibák továbbítását. Nem tesztelik az éles
Foundry-generálást, amelyhez beállított telepítés és hitelesítő adatok szükségesek.
Az ál-szolgáltatóval végzett tesztek nem igazolják a regionális elérhetőséget, a modell támogatását vagy az éles
hitelesítést.

## Emberi felügyelet

A generálási beállítások nem jelentenek beleegyezést, és a modellhívás nem ingyenes. Tartsa külön ezt a három
szempontot:

| Szempont | Hol tanul róla |
| --- | --- |
| **Költség**: korlátozza a tokenek számát, a késleltetést, az egyidejűséget és a szolgáltatói kiadásokat | [Skálázás: a szolgáltatói költségek korlátozása](../mcp-scaling/README.md) és a fenti előbeállítások |
| **Beleegyezés**: hagyja jóvá, mielőtt egy eszköz üzenetet küld, pénzt költ vagy adatot módosít | [Biztonsági gyakorlat: értékelje az eszközkérést](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Hiányzó bemenet**: a kiszolgálónak szüksége van egy nem érzékeny értékre a felhasználótól | [3.18: többlépéses oda-vissza kérések](../../03-GettingStarted/18-multi-round-trip/README.md) |

A 3.18-at csak hiányzó bemenet bekérésére használja. A kiszolgáló egy
`resultType: "input_required"` kiegészítési kéréssel tér vissza, az ügyfél pedig
a felhasználó válaszával újra elküldi az eredeti hívást. Ez a válasz bemenet, nem pedig
jóváhagyás pénzköltésre, és nem MCP Sampling: ebben a leckében közvetlenül a
modellszolgáltatót hívjuk meg.
Az operatív naplókhoz használjon stderr-t vagy OpenTelemetryt; ha protokollszintű
naplózást tart fenn, tartsa tiszteletben a hívó kérésenkénti
`io.modelcontextprotocol/logLevel` beállítását, és ne bocsásson ki protokollnaplót enélkül.

## Feladat

Adjon hozzá egy tesztelt, kisebb kimeneti keretet használó összefoglalási előbeállítást. Értékelje
ugyanazokon a bemeneteken, mint a `explain`megoldást, mérje meg a késleltetést és a válasz minőségét, és
rögzítse a telepítés verzióját. Magyarázza el, miért nem garantálja a gondolkodási erőfeszítés módosítása a
helyességet vagy a determinisztikus működést.

## Megjegyzés az örökölt megoldásokról

Az MCP Sampling elavult a `2026-07-28`verzióban; az új megvalósításoknak közvetlenül a
szolgáltatói API-kat kell hívniuk. Kompatibilitási karbantartás esetén a sampling-kérések
MRTR-t használnak, nem kéretlen `sampling/createMessage` hívásokat. Ne adjon hozzá
sampling-képességet a példához.

## Ellenőrzés és összefoglalás

Ha a gondolkodási erőfeszítést erre állítja: `none` garantálja, hogy minden alkalommal ugyanazt a választ kapja?
Nem. A telepítés és a szolgáltató továbbra is változó eredményeket adhat. Az MCP továbbítja az
eszközkérést; a beállított szolgáltató végzi a generálást, és neki kell érvényesítenie
a saját hozzáférési és költségszabályozását.

## Hivatkozások

- [Elavult funkciók](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI-kompatibilis végpont](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Mi következik?

**Előző:** [útválasztás](../mcp-routing/README.md) ·
**Következő:** [skálázás](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->