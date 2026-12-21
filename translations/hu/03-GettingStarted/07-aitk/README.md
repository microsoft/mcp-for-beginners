# Szerver használata a Microsoft Foundry Toolkit for Visual Studio Code-dal

Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő; opcionális. **Becsült idő:** 45–90 perc, a
beállítás nélkül. **Előfeltétel:** [Az első szervered](../01-first-server/README.md).

**Opcionális útvonal:** Kezdd azzal, hogy [létrehozod az első szerveredet](../01-first-server/README.md);
majd térj vissza [a tanulási útvonalhoz](../README.md#your-learning-path).

Amikor AI-ügynököt építesz, nem csak az intelligens válaszok generálásáról van szó; arról is gondoskodnod kell, hogy az ügynök cselekedni is tudjon. Ebben segít a Model Context Protocol ((MCP),) amely egyszerűvé teszi az ügynökök számára a külső eszközök és szolgáltatások egységes módon történő elérését. Képzeld el úgy, mintha az ügynöködet egy olyan eszköztárhoz csatlakoztatnád, amelyet *valóban* használhat.
Ez csak egy hasonlat, nem a Microsoft Foundry Toolbox terméke; lásd:
[Toolkit, Toolbox és bridge összehasonlítása](#toolkit-vs-toolbox-vs-bridge).

Tegyük fel, hogy az ügynöködet csatlakoztatod a számológép MCP-szerveredhez. Ekkor az ügynököd már matematikai műveleteket is végezhet, ha például azt a kérést kapja: „Mennyi 47-szer 89?” — nincs szükség a logika beégetésére vagy egyedi API-k létrehozására.

## Áttekintés

Ez a lecke bemutatja, hogyan csatlakoztathatsz egy számológép MCP-szervert egy ügynökhöz a következővel:
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
így az ügynök természetes nyelven megadott kérések alapján matematikai műveleteket végezhet.

A Microsoft Foundry Toolkit egyszerűbbé teszi a generatív
AI-alkalmazások fejlesztését és tesztelését helyben futó és felhőben üzemeltetett modellekkel.

*Megjegyzés*: A Toolkit jelenleg Python- és TypeScript MCP-sablonokat támogat.

## Toolkit, Toolbox és bridge összehasonlítása

A három hasonló név három különböző dolgot jelent
([a fogalomtárban](../../00-Introduction/glossary.md#foundry-toolkit)).

| Név | Mi ez? | Mikor használd? | További információ |
| --- | --- | --- | --- |
| **Foundry Toolkit** | A Visual Studio Code bővítménye, amelyet ebben a leckében használunk | Ügynököket és MCP-szervereket fejlesztesz a szerkesztődben | [A Toolkit áttekintése](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Felügyelt MCP-végpont egy Foundry-projektben, amely számos eszközt támogat: MCP-szervereket, OpenAPI-t, A2A-t, webes keresést és egyebeket | Több ügynöknek van szüksége egy közös, szabályozott végpontra; Azure szükséges hozzá (fizetős erőforrások) | [A Toolbox áttekintése](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | A kurzus egyik mintája: a gazdakódod függvényeszközökként kínál MCP-eszközöket egy Foundry-ügynöknek | Azt szeretnéd, hogy a kódod hagyja jóvá és futtassa az egyes hívásokat | [5.13. lecke](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) és [függvényhívás](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

A Toolkit képes kezdőkódot létrehozni egy toolboxhoz. A Toolbox olyan eszköze, amelynél a
`require_approval=always` nem blokkol `tools/call`beállítás van megadva, ezért az ügynök kódjának
[előbb meg kell kérdeznie a felhasználót](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protokollal kapcsolatos megjegyzés:** A Toolbox MCP 2026-07-28-kompatibilitását nem
> teszteltük; ez a kurzus nem állítja, hogy kompatibilis. Kövesd nyomon itt:
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Tanulási célok

A lecke végére képes leszel:

- MCP-szerver használatára a Microsoft Foundry Toolkit segítségével.
- Ügynökkonfiguráció beállítására, hogy az felderítse és használja az MCP-szerver által biztosított eszközöket.
- MCP-eszközök természetes nyelven történő használatára.

## Megközelítés

Nagy vonalakban a következőképpen járunk el:

- Létrehozunk egy ügynököt, és megadjuk a rendszerpromptját.
- Létrehozunk egy számológépeszközöket kínáló MCP-szervert.
- Összekapcsoljuk az Agent Buildert az MCP-szerverrel.
- Természetes nyelven teszteljük az ügynök eszközhívásait.

Most, hogy áttekintettük a folyamatot, állítsunk be egy AI-ügynököt, amely az MCP-n keresztül külső eszközöket használva bővíti a képességeit!!

## Előfeltételek

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 és egy Microsoft Foundry-projekt modelltelepítéssel.
  A modellkérések díjkötelesek lehetnek.

## Gyakorlat: Szerver használata

Ebben a gyakorlatban egy ügynököt építesz, futtatsz és bővítesz az alábbi eszközökkel:
egy MCP-szerver a Visual Studio Code-ban, a Microsoft Foundry Toolkit segítségével.

### -0. lépés: Microsoft Foundry GPT-5.1-telepítés hozzáadása

Hozz létre egy Microsoft Foundry-erőforrást, telepítsd a **GPT-5.1**, modellt, majd add hozzá a telepítést
a **My Models**. listához. A telepítés kiválasztásakor tekintsd át a
[modellek kivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Nyisd meg a **Microsoft Foundry Toolkitet** a **tevékenységsávból**.
1. A **Katalógus** részben válaszd ki a **Modellek** elemet a **modellkatalógus**. megnyitásához. A **Modellek** kiválasztásával megnyílik a **modellkatalógus** egy új szerkesztőlapfülön.
1. Csatlakoztasd a Microsoft Foundry-projektedet, és válaszd ki a **GPT-5.1** telepítést.
1. Kattints a **+ Hozzáadás** gombra a telepítés hozzáadásához a **My Models** listához.
1. A **tevékenységsávon**, ellenőrizd, hogy a telepítés megjelenik-e a listában.

### -1. lépés: Ügynök létrehozása

Az **Agent (Prompt) Builder** segítségével saját AI-alapú ügynököket hozhatsz létre és szabhatod testre őket. Ebben a szakaszban létrehozol egy új ügynököt, és hozzárendelsz egy modellt, amely a beszélgetést működteti.

1. Nyisd meg a **Microsoft Foundry Toolkitet** a **tevékenységsávból**.
1. Az **Eszközök** részben válaszd ki az **Agent (Prompt) Builder**. elemet. Az **Agent (Prompt) Builder** egy új szerkesztőlapfülön nyílik meg. **Agent (Prompt) Builder** egy új szerkesztőlapfülön nyílik meg.
1. Kattints az **+ New Agent** gombra. A bővítmény egy telepítővarázslót indít a **Parancskatalóguson**.
1. keresztül. Add meg az ügynök nevét: **Calculator Agent** majd nyomd meg az **Enter**.
1. billentyűt. Az **Agent (Prompt) Builder**, részben válaszd ki a **GPT-5.1** Foundry-telepítésedet.

### -2. lépés: Rendszerprompt létrehozása az ügynökhöz

Miután létrejött az ügynök váza, meg kell határoznod a személyiségét és célját. Ebben a szakaszban a **Rendszerprompt létrehozása** funkcióval leírod az ügynök kívánt viselkedését — ebben az esetben egy számológép-ügynökét —, majd megkéred a modellt, hogy készítse el helyetted a rendszerpromptot.

1. A **Promptok** részben kattints a **Rendszerprompt létrehozása** gombra. Ez a gomb megnyitja a promptkészítőt, amely AI segítségével rendszerpromptot hoz létre az ügynökhöz.
1. A **Prompt létrehozása** ablakban add meg a következőt: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Kattints a **Létrehozás** gombra. A jobb alsó sarokban értesítés jelzi, hogy a rendszerprompt létrehozása folyamatban van. Ha a prompt elkészült, megjelenik a **Rendszerprompt** mezőben, az **Agent (Prompt) Builder**.
1. Ellenőrizd a **rendszerpromptot** és szükség esetén módosítsd.

### -3. lépés: MCP-szerver létrehozása

Most, hogy meghatároztad az ügynök rendszerpromptját — amely irányítja a viselkedését és a válaszait —, ideje gyakorlati képességekkel felvértezni. Ebben a szakaszban létrehozol egy számológép MCP-szervert, amely összeadást, kivonást, szorzást és osztást végző eszközöket kínál. A szerver lehetővé teszi, hogy az ügynök természetes nyelvű kérésekre valós időben matematikai műveleteket hajtson végre.

![A Calculator Agent felület alsó részének képernyőképe a Microsoft Foundry Toolkit for Visual Studio Code-ban.](../../../../translated_images/hu/aitk-add-mcp-server.9742cfddfe808353.webp)

A Microsoft Foundry Toolkit sablonokat tartalmaz MCP-szerverek létrehozásához. A számológép MCP-szerveréhez
a Python-sablont fogjuk használni.

Ebben a helyi gyakorlatban a szervert csak a loopback interfészhez kösd. Ne küldj bizalmas
adatokat promptokban, és ne ossz meg hitelesítő adatokat; a modell szolgáltatója megkapja a promptokat.

*Megjegyzés*: A Toolkit jelenleg Python- és TypeScript MCP-sablonokat támogat.

1. Az **Eszközök** részben, az **Agent (Prompt) Builder**, felületén kattints az **+ MCP Server** gombra. A bővítmény egy telepítővarázslót indít a **Parancskatalóguson**.
1. keresztül. Válaszd ki az **+ Add Server**.
1. lehetőséget, majd a **Create a New MCP Server**.
1. lehetőséget. **Válaszd a** python-weather
1. sablont. Válaszd ki a **Default folder** lehetőséget az MCP-szerver sablonjának mentéséhez.
1. Add meg a szerver következő nevét: **Calculator**
1. Megnyílik egy új Visual Studio Code-ablak. Válaszd a **Yes, I trust the authors**.
1. lehetőséget. A terminálban (**a Terminal** > **menü New Terminal**)parancsával hozz létre virtuális környezetet: `python -m venv .venv`
1. A virtuális környezet aktiválásához használd a terminált:
    1. Windows PowerShell – `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux – `source .venv/bin/activate`
1. Nyisd meg a **pyproject.toml** fájlt, és ellenőrizd, hogy a `mcp` függőség a leckében használt 2.x Python SDK-verzióra van-e rögzítve: `"mcp[cli]>=2.3.0,<3"`.
1. A függőségek telepítéséhez használd a terminált: `pip install -e .[dev]`
1. Az **Intéző** nézetben, a **tevékenységsávon**, bontsd ki a **src** könyvtárat, majd válaszd ki a **server.py** fájlt a szerkesztőben való megnyitáshoz.
1. Cseréld le a **server.py** fájl kódját a következőre, majd mentsd a fájlt:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Nyisd meg a **src/\_\_init\_\_.py**. fájlt. Az mcp 2.x verziójában a `host` és a `port` paramétereket a rendszer a `server.run()` függvénynek adja át, nem pedig a `server.settings`objektumon állítja be. Ha a sablon tartalmazza a `server.settings.port = port` és a `server.settings.host = "127.0.0.1"`sorokat, távolítsd el ezt a kettőt, és módosítsd az ugyanabban az ágban lévő `server.run(...)` hívást úgy, hogy a szerver a Streamable HTTP-átvitelt használja a (végpontnál, `/mcp`) az elavult SSE-átvitel helyett:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Nyisd meg a **.aitk/mcp.json**. fájlt. Ha a szerverbejegyzés a `"type": "sse"` értéket használja, és a URL végződése `/sse`, módosítsd úgy, hogy az Agent Builder a Streamable HTTP-végponthoz csatlakozzon ((hagyd meg a sablon által létrehozott szervernevet és portot)):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4. lépés: Az ügynök futtatása a számológép MCP-szerverével

Most, hogy az ügynököd eszközökkel rendelkezik, ideje használatba venni őket!! Ebben a szakaszban promptokat küldesz az ügynöknek annak tesztelésére és ellenőrzésére, hogy az ügynök a megfelelő eszközt használja-e a számológép MCP-szerveréről.

![A Calculator Agent MCP-számológépeszközöket hív meg a Microsoft Foundry Toolkitben.](../../../../translated_images/hu/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

A számológép MCP-szervert a helyi gépeden futtatod. Az **Agent
Builder** MCP-klienst biztosít, amely csatlakozik hozzá.

1. Nyomd meg a `F5` gombot az MCP-szerver hibakeresésének elindításához. Az **Agent (Prompt) Builder** egy új szerkesztőlapfülön nyílik meg. A szerver állapota a terminálban látható.
1. Az **Felhasználói prompt** mezőben, az **Agent (Prompt) Builder**, felületén add meg a következő promptot: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Kattints a **Futtatás** gombra az ügynök válaszának létrehozásához.
1. Ellenőrizd az ügynök kimenetét. A helyes számtani eredmény: **$55**.
1. Ellenőrizd az eszközhívás részleteit. A modell más eszközöket is választhat, vagy
   eszköz használata nélkül is válaszolhat. Egy eszközöket használó futtatás például a következő lépésekből állhat:
    - Az ügynök kiválasztja a **multiply** és a **subtract** eszközt.
    - A megfelelő `a` és `b` értékek a **multiply** eszközhöz vannak rendelve.
    - A megfelelő `a` és `b` értékek a **subtract** eszközhöz vannak rendelve.
    - Az egyes eszközök válasza a megfelelő **Eszköz válasza**.
    - A modell végső kimenete a végső **Modellválasz**.
1. Küldj további promptokat az ügynök további teszteléséhez. A meglévő promptot a **Felhasználói prompt** mezőbe kattintva módosíthatod: jelöld ki, és cseréld le a meglévő promptot.
1. Ha befejezted az ügynök tesztelését, leállíthatod a szervert a **terminálban** a következő beírásával: **CTRL/CMD+C** a kilépéshez.

## Hibaelhárítás

Ha a függőségek telepítése nem sikerül, ellenőrizd a Python-verziót és a terminál
kimenetét, majd aktiváld a virtuális környezetet, és próbáld újra. Ha az ügynök
nem tud csatlakozni, ellenőrizd a létrehozott portot és a szerver terminálkimenetét.

## Feladat

Próbálj meg egy újabb eszközbejegyzést hozzáadni a **server.py** fájlhoz ((például egy szám négyzetgyökének visszaadásához)). Küldj olyan további promptokat, amelyek arra késztetik az ügynököt, hogy használja az új eszközödet (vagy a meglévő eszközeit). Az újonnan hozzáadott eszközök betöltéséhez indítsd újra a szervert.

## Megoldás

[Megoldás](./solution/README.md)

## Legfontosabb tudnivalók

A fejezet legfontosabb tanulságai:

- A Microsoft Foundry Toolkit képes MCP-szerverek és azok eszközeinek használatára.
- Új eszközöket adhatsz az MCP-szerverekhez, így az ügynök képességei az igények változásával bővíthetők.
- A Microsoft Foundry Toolkit MCP-szerver-sablonokat is tartalmaz egyéni eszközök létrehozásához.

## Ellenőrizd, mennyit tanultál

Mit kell tenned, miután új eszközt adtál egy futó szerverhez? Indítsd újra a
szervert, majd ellenőrizd, hogy a gazdagép felderíti és meghívja-e az új eszközt.

## További források

- [A Microsoft Foundry Toolkit dokumentációja](https://aka.ms/AIToolkit/doc)

## Mi következik?

Térj vissza [a tanulási útvonalhoz](../README.md#your-learning-path) a folytatáshoz
fő tanulságok és biztonsági szakasz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->