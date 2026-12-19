# Esettanulmány: Azure DevOps elemek frissítése YouTube adatokkal MCP segítségével

> **Jogi nyilatkozat:** Léteznek már online eszközök és jelentések, amelyek automatizálni tudják az Azure DevOps elemek frissítését olyan platformokról származó adatokkal, mint a YouTube. Az alábbi forgatókönyvet kizárólag mintáként közöljük annak bemutatására, hogyan alkalmazhatók az MCP eszközök automatizálási és integrációs feladatokra.

## Áttekintés

Ez az esettanulmány egy példát mutat be arra, hogy a Model Context Protocol (MCP) és eszközei hogyan használhatók az Azure DevOps (ADO) munkafeladatok online forrásokból, például a YouTube-ról származó információkkal történő automatikus frissítésére. A leírt forgatókönyv csak egy illusztráció ezeknek az eszközöknek a szélesebb körű képességeire, amelyek sok hasonló automatizálási igényhez alkalmazhatók.

Ez a lecke a következőre összpontosít: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Időtartam:** 20–40 perc, a beállítás és
az üzembe helyezés kivételével. Végezd el a [dokumentációs esetet](./docs-mcp/README.md) és
tekintsd át [az MCP biztonságát](../02-Security/README.md). Az alábbi gyakorlat egy
papíralapú tervezési feladat: nincs szükség fiókokra vagy módosításokra. A munkaelem egy
Azure DevOps-rekord, amelynek revíziója az általad olvasott verziót azonosítja.

## Tanulási célok

- Kövesse nyomon az adatokat egy munkaelemtől egy böngészőeszközön át egészen a javasolt módosításig.
- Magyarázza el, miért fontosak a jóváhagyási és felülvizsgálati ellenőrzések egy írási művelet esetében.

Ebben a példában egy Advocate nyomon követi az online szekciókat ADO elemek használatával, ahol minden elem egy YouTube videó URL-jét tartalmazza. Az MCP eszközök segítségével az Advocate ismételhető és automatizált módon naprakészen tudja tartani az ADO elemeket a legfrissebb videó metrikákkal, például megtekintésszámmal. Ez a megközelítés általánosítható más esetekben is, amikor online forrásból származó információt kell integrálni az ADO-ba vagy más rendszerekbe.

## Forgatókönyv

Egy Advocate felelős az online szekciók és közösségi elköteleződések hatásának nyomon követéséért. Minden szekciót rögzít az ADO 'DevRel' projektjében, mint munkafeladatot, és a munkafeladat tartalmaz egy mezőt a YouTube videó URL-jével. A szekció elérésének pontos jelentéséhez az Advocate-nek frissítenie kell az ADO elemet a videó jelenlegi megtekintésszámával és az információ lekérésének dátumával.

## Használt eszközök

Ez egy koncepcionális, külső szolgáltatást használó munkafolyamat, nem futtatható példa.
A célprotokoll-verzió támogatását itt nem ellenőriztük.
Kövesse a beállítási útmutatójukat, és csatlakozás előtt ellenőrizze a kompatibilitást.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Programozott hozzáférést és frissítéseket tesz lehetővé az ADO munkafeladatokhoz MCP-n keresztül.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Böngészőműveleteket automatizál élő adatok kinyeréséhez weboldalakról, például YouTube videó statisztikákból.

## Lépésről lépésre munkafolyamat

1. **Az ADO-elem azonosítása**: Kezdésként add meg az ADO-munkaelem azonosítóját (pl. 1234) a „DevRel” projektben.
2. **A YouTube-URL lekérése**: Az Azure DevOps MCP-eszközzel kérd le a YouTube-URL-t a munkaelemből.
3. **A videómegtekintések számának kinyerése**: A Playwright MCP-eszközzel nyisd meg a YouTube-URL-t, és nyerd ki az aktuális megtekintésszámot.
4. **Az ADO-elem áttekintése és frissítése**: Jelenítsd meg a lekért megtekintésszámot, a forrás-URL-t,
   a lekérés időbélyegét és a javasolt mezőmódosítást jóváhagyásra, mielőtt az adatokat
   az Azure DevOps-eszközzel beírnád. Őrizd meg a munkaelem nem kapcsolódó tartalmát, és
   az API verzióellenőrzésével kerüld el az egyidejű módosítások felülírását. Ha a
   megtekintésszám nem olvasható le megbízhatóan, jelentsd elérhetetlenként ahelyett, hogy
   értéket találnál ki vagy nullát írnál be.

## Példa prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Technikai megvalósítás

- **Összehangolás**: A gazdaalkalmazás vagy ügynök különálló MCP
  klienseket koordinál az Azure DevOpshoz és a Playwrighthez. Az MCP hozzáférést biztosít az egyes szerverek
  eszközeihez; önmagában nem ütemezi a munkafolyamatokat, és nem teszi az egyik szervert vezénylővé.
- **Bizalmi határ**: A böngészőoldalakat és a munkaelemek szövegét nem megbízható adatként kezelje,
  ne utasításként. A böngésző navigációját korlátozza a várt nyilvános videó
  forrásra, és csak a jóváhagyott szerkesztéshez szükséges munkaelem-engedélyeket adja meg.
- **Automatizálás**: A folyamat manuálisan indítható, vagy rendszeres időközönkénti futásra ütemezhető az ADO-elemek naprakészen tartásához.
- **Bővíthetőség**: Ugyanez a minta kiterjeszthető az ADO-elemek frissítésére más online mutatókkal (például kedvelésekkel, hozzászólásokkal) vagy más platformokról származó mutatókkal.

## Gyakorlás és ellenőrzés

Anélkül, hogy bármelyik szolgáltatáshoz csatlakoznál, írj egy javasolt frissítést ehhez az elemhez `1234`:
tartalmazzon egy forrás-URL-t, egy megfigyelt darabszámot, annak lekérési idejét, valamint az elem
verzióját. Kitalált értékeket használj, és jelöld is őket kitaláltnak. Ha hiányzik a darabszám,
a javaslatodban ez álljon: „nem érhető el”, és ne frissíts semmit. Ha a verzió
az elolvasása után megváltozott, olvasd el újra, és kérj jóváhagyást a módosított javaslathoz.
Opcionális, éles környezetben történő megvalósítás esetén ellenőrizd, hogy a kiválasztott eszköz támogatja-e a verzió ellenőrzését
az írások engedélyezése előtt; ha nem támogatja, ne folytasd egy
nem védett frissítéssel.

## Összefoglaló

- **Hatékonyság**: Automatizálja a videómutatók lekérését és frissítését, így csökkenti az ügyféltámogatók manuális munkáját.
- **Pontossági cél**: A megfigyelt darabszámot és a lekérés időpontját rögzítse, ahelyett hogy
  pontos, valós idejű mutatót állítana. Az oldalelrendezés változásai, a rövidített értékek és
  az elérhetetlen tartalmak megakadályozhatják az adatok kinyerését; ha rendelkezésre áll, részesítse előnyben az engedélyezett strukturált
  adat-API-t.
- **Megismételhetőség**: Újrafelhasználható munkafolyamatot biztosít más adatforrásokkal vagy mutatókkal kapcsolatos hasonló helyzetekhez.

## Hivatkozások

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Mi következik

- Előző opcionális eset: [Utazási irodák](./travelagentsample.md)
- Következő opcionális eset: [API-kezelés](./apimsample.md)
- Vissza ide: [Esettanulmányok áttekintése](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->