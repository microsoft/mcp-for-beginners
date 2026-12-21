# 2. labor: Böngészőügynök csatlakoztatása modern MCP-eszközökhöz

Hozzon létre egy böngészőautomatizálási ügynököt, amely felderíti az eszközöket, és egy oldalon navigál a
Playwright segítségével, majd opcionálisan Microsoft Foundry-modellnek küldi az eszközök eredményeit.
Ez a lecke a következőt célozza: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Szint:** Középhaladó. **Időtartam:** 45–90 perc, a beállítás, a letöltések
és a felhő-erőforrások kiépítése nélkül.

## Tanulási célok

- Különböztesse meg az ügynökgazdagépet, az MCP-klienst, a szervert és a modell szolgáltatói API-ját.
- Fedezze fel a szerver képességeit az elavult inicializálási kézfogás nélkül.
- Navigáljon egy oldalon, és nyerje ki a látható tartalmat egy valódi, fej nélküli böngészővel.
- Alakítsa át a típusos MCP-eszközsémákat és -eredményeket modell-szolgáltatói üzenetekké.
- Korlátozza az engedélyeket, a költségeket és az eszközhívási ciklusokat.

## Előfeltételek

Végezze el a [1. labort](../lab1/README.md), majd telepítse a CPython **3.13.17**.
A példa az MCP SDK **2.3.0**, a Playwright **1.65.2**, az OpenAI SDK **3.59.0**,
és az opcionális debugpy verzióját rögzíti. **1.8.22**. A telepítési parancsok, mindkét transzport és a tesztek
megtalálhatók a [futtatható mintában](code/README.md).

## A böngészőeszköz működése

A [böngészőszerver](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) a Python SDK-t használja, és becsomagolja a
Playwright Chromium API-ját. A Playwright Pythonból vezérli a böngészőt. A
szerver egyetlen eszköze, a `inspect_lesson_page`, a mellékelt oldalt tölti be
a Playwright-kérések elfogásával; minden más böngészőkérés
megszakad. Nincs szükség fiókra, webhelyek lekaparására, fájlfeltöltésre vagy valódi webhely módosítására.
Ez egy szándékosan korlátozott böngészőadapter, nem helyettesíti
a külső Playwright MCP-projekt összes eszközét.

## Futtassa és vizsgálja meg az ügynököt

1. Kövesse a [mintabeállítást](code/README.md#install-and-run) és futtassa a `agent.py`
   nélkül `--model`.
2. Keresse meg a `MCP 2026-07-28` és a `"resultType": "complete"` kimenetben.
   A strukturált eredmény címe `MCP browser lesson` és három
   címsor: `Browser automation with MCP`, `Discover`, valamint `Inspect`.
3. Hasonlítsa össze a visszaadott szöveget a [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html)-mal. Módosítsa a
   szöveget a helyi példányban, futtassa újra az ügynököt, és figyelje meg a megváltozott kimenetet.
   Ezután állítsa vissza az eredeti szöveget.

Nyissa meg az [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py)fájlt. A kapcsolat rögzített verziót használ
`mode="2026-07-28"` és kifejezetten elküldi a `client.session.send_discover("2026-07-28")`
paramétert, majd ellenőrzi és elfogadja a választ. Egy gyorsítótárazott vagy szintetikus
felderítési eredmény nem elegendő a szerver válaszának bizonyítékául.
Az SDK minden kérést protokollverzióval és kliensképességekkel lát el;
nincs inicializálási kézfogás vagy implicit protokoll-munkamenet.

A modellintegráció felsorolja az eszközöket, mindegyiket továbbítja `input_schema` a szolgáltatónak,
rögzíti az asszisztens eszközhívási azonosítóit, meghívja a kiválasztott eszközt, majd visszaadja a
teljes strukturált eredményt a hozzá illeszkedő eszközüzenetben. Ismeretlen eszközök és
hibás argumentumok esetén kifejezett hibát jelez. Nyolc modellkör korlátozza a ciklust.

## Modell vagy vizuális gazdagép csatlakoztatása

Az [opcionális modellútvonal](code/README.md#optional-microsoft-foundry-inference)
Azure OpenAI-t használ a Microsoft Foundry Models `/openai/v1/` API-ján keresztül. Adja meg a
saját üzembehelyezési nevét a `AZURE_OPENAI_DEPLOYMENT`segítségével. A `--model`
használatával történő futtatás inferenciaköltségekkel jár; az alapértelmezett futtatás nem.

Asztali vizuális gazdagéphez indítsa el a `browser_server.py http` -t, és adjon hozzá egy egyéni
Streamable HTTP-szervert itt: `http://127.0.0.1:3001/mcp`. Használja az
[Inspector 2.18.0-t](../inspector/README.md) vagy olyan Toolkit-verziót, amely támogatja
az aktuális protokollt. Ne válasszon ki minden eszközt egy külső katalógusból csak
azért, hogy létrejöjjön a kapcsolat. Ellenőrizze a felderítést, és csak az ehhez a gyakorlathoz szükséges eszközt
engedélyezze.

Ha a gazdagép továbbra is ezt küldi: `initialize`, az nem bizonyítja a labor aktuális
protokollútvonalát. Használja a rögzített Python-klienst a csendes visszaminősítés helyett.
A távoli, Foundry által üzemeltetett ügynökök nem férnek hozzá ehhez a loopback végponthoz.

## Tesztelés és átgondolás

A modul könyvtárából használja a [teljes tesztparancsot](../README.md#install-and-test-the-complete-module).
A böngészőteszt valódi Chromiumot futtat a mellékelt tesztoldalon; a szolgáltatótesztek
a tényleges OpenAI SDK-t használják típusos HTTP-válaszokkal és valódi MCP-eszközútválasztással.
Nem használ felhőbeli hitelesítő adatokat.

Magyarázza el, melyik határ akadályozza meg, hogy az oldal tartalma utasításokká váljon,
miért nincs ennek az eszköznek tetszőleges URL-paramétere, és hogyan
`resultType`/`structuredContent` térnek el a mezők a szolgáltatói csevegőüzenetektől.

**Ellenőrzés:** A modell az oldal szövegét nem megbízható eszközadatként kapja meg, míg a
szerver a navigációt a mellékelt oldalra korlátozza. Az MCP-eredmény leírja az
eszközhívást; a szolgáltatói üzenetek hordozzák a beszélgetést és az eszközválaszt.
Önmagukban a modellutasítások nem jelentenek végrehajtási korlátot.

Ha hiányzik a Chromium, futtassa újra a böngésző telepítési parancsát a mintakörnyezetben.
Kapcsolati vagy szolgáltatói hibák esetén tekintse meg a
[minta hibaelhárítási útmutatóját](code/README.md#troubleshooting).

Felderített egy szervert, és megvizsgált egy korlátozott oldalt. Térjen vissza
az [előző leckéhez: 1. labor](../lab1/README.md), vagy folytassa a
[3. labor: Időjárás-szerver létrehozása és hibakeresése](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->