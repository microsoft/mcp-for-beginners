# GitHub Copilot Agent módban használt szerver

A lecke célja a [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő. **Becsült idő:** 45–90 perc, a beállítást nem számítva.
**Előfeltétel:** [Kliens létrehozása](../02-client/README.md), egy helyi MCP
szerver, Visual Studio Code és a GitHub Copilot-bővítmény.
A gyakorlat Node.js 26.14.0 LTS-t és a teljes adattár klónozott példányát használja.

**Útvonal:** [Előző: Kliens LLM-mel](../03-llm-client/README.md) |
[Következő: stdio-átvitel](../05-stdio-server/README.md).

A Visual Studio Code a GitHub Copilottal MCP-gazdagép. A gazdagép minden szerverhez létrehoz egy
MCP-klienst, így az adott szerver eszközei elérhetővé válnak a
szerkesztőben. Egy GitHub MCP-szerver például lehetővé teszi, hogy a GitHubon
parancsok terminálba gépelése helyett promptokkal dolgozz.

## Áttekintés

Ez a lecke azt mutatja be, hogyan csatlakoztathatunk egy MCP-szervert egy Copilot-munkamenethez a
Visual Studio Code-ban.

## Tanulási célok

A lecke végére képes leszel:

- MCP-szervert használni a Visual Studio Code-on keresztül.
- Képességeket, például eszközöket futtatni a GitHub Copilot segítségével.
- Úgy beállítani a Visual Studio Code-ot, hogy megtalálja és kezelje az MCP-szervert.

## Használat

A VS Code felületén add hozzá a szervert egy Copilot-munkamenethez. A szerver indítása előtt tekintsd át annak
parancsát és engedélyeit.

### Korábbi felületi példák

Ezek a képernyőképek egy korábbi felületet mutatnak. A Copilot-munkamenetekhez kövesd az alábbi
aktuális lépéseket.

![Korábbi csevegési mód menü, kiválasztott Agent móddal.](../../../../translated_images/hu/chat-mode-agent.729a22473f822216.webp)
![Korábbi eszközválasztó, amely a fetch és memory szerverek eszközeit sorolja fel.](../../../../translated_images/hu/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Korábbi szerverlista, amelyen a fetch és memory szerverek leállított állapotban láthatók.](../../../../translated_images/hu/mcp-list-servers.fce89eefe3f30032.webp)

A következő szakaszokban részletesebben bemutatjuk a vizuális felület használatát.

## Megközelítés

Nagy vonalakban a következőképpen kell eljárnunk:

- Állítsunk be egy fájlt az MCP-szerver megtalálásához.
- Indítsuk el, és/csatlakozzunk az említett szerverhez, hogy felsorolja a képességeit.
- Használjuk ezeket a képességeket a GitHub Copilot Chat felületén keresztül.

Most, hogy már értjük a folyamatot, próbáljunk meg egy gyakorlatban MCP-szervert használni a Visual Studio Code-ban.

## Gyakorlat: Szerver használata

Ebben a gyakorlatban beállítjuk a Visual Studio Code-ot, hogy megtalálja az MCP-szerveredet, így az használható lesz a GitHub Copilot Chat felületéről.

### -1- A szerver felépítése

Ez a példa feltételezi, hogy megnyitottad ezt az adattárat a VS Code-ban, és a
[TypeScript első szerverét](../01-first-server/solution/typescript/README.md).
először a saját projektmappájában kell felépíteni:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- A szerver hozzáadása a Copilothoz

1. Egy VS Code-csevegési munkamenetben válaszd ki a **Copilotot** munkamenet céljaként.
1. Nyisd meg a Parancskatalógust, futtasd a **MCP: Add Server**, parancsot, majd válaszd a **Command
   (lehetőséget a stdio-hoz.)**.
1. Add meg a `node` értéket, majd a lefordított
   `01-first-server/solution/typescript/build/index.js` fájl abszolút elérési útját a munkapéldányodban.
   Ha az elérési út szóközöket tartalmaz, tedd idézőjelek közé.
1. Nevezd el a szervert `hello-mcp`, majd válaszd a **Global** > **lehetőséget a Copilot Globalhoz.**.
   Elfogadás előtt tekintsd át a szerver megbízhatóságára vonatkozó figyelmeztetést.

Az irányított beállítás a Copilot natív konfigurációját használja. A régebbi
`.vscode/mcp.json` `servers` formátumot a szerkesztő kezeli, és az
elavult Local harness része; a jogosult meglévő bejegyzések továbbíthatók, de
új Copilot-beállításnál nem ezt kell alapértelmezettként használni. Lásd a
[konfigurációs hivatkozást](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
a munkaterületek megosztásával és a kompatibilitással kapcsolatban.

### -3- Eszköz futtatása

1. Kérd meg a Copilotot, hogy használja az `hello-mcp` addition eszközt a 22 és az 1 összeadására.
1. Ha a rendszer kéri, tekintsd át és hagyd jóvá az eszközhívást. Ellenőrizd az eszközhívás részleteit,
   hogy megerősítsd, az `add` eszközt használta, és 23-at adott vissza.

Ha a szerver nem indul el, ellenőrizd az abszolút elérési utat, győződj meg róla, hogy a `node` a
PATH változóban szerepel, és vizsgáld meg a szerver kimenetét a következőn keresztül: **MCP: List Servers**. További
segítségért lásd az [MCP-hibaelhárítást](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Feladat

Add hozzá a szervert a Copilothoz, hívd meg az `add` eszközét, és vizsgáld meg az eredményt.
Ezután tiltsd le a szervert, ha már nincs rá szükséged.

## Megoldás

[Megoldás](./solution/README.md)

## Legfontosabb tudnivalók

A fejezet legfontosabb tanulságai a következők:

- A Visual Studio Code a GitHub Copilottal olyan gazdagép, amely minden csatlakoztatott MCP-szerverhez
  létrehoz egy klienst.
- A szerverekkel a GitHub Copilot Chat felületén keresztül léphetsz kapcsolatba.
- A Copilot natív konfigurációja eltér a szerkesztő által kezelt régebbi formátumtól.
  Ne helyezz API-kulcsokat megosztott konfigurációs fájlokba.

## Ellenőrizd a tudásodat

Miért kell a csevegési válasz mellett az eszközhívást is ellenőrizni? Az eszközhívás részletei
megmutatják, hogy melyik MCP-eszközt hívták meg, és mit adott vissza.

## Példák

- [Java-számológép](../samples/java/calculator/README.md)
- [.NET-számológép](../samples/csharp/README.md)
- [JavaScript-számológép](../samples/javascript/README.md)
- [TypeScript-számológép](../samples/typescript/README.md)
- [Python-számológép](../samples/python/README.md)

## További források

- [Visual Studio-dokumentáció](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Mi következik?

- Következő: [stdio-szerver létrehozása](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->