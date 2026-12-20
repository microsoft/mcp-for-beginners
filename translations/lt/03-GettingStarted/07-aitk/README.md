# Serverio naudojimas su Microsoft Foundry Toolkit for Visual Studio Code

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems; neprivaloma. **Numatoma trukmė:** 45–90 minučių, neįskaitant
sąrankos. **Būtina sąlyga:** [Jūsų pirmasis serveris](../01-first-server/README.md).

**Neprivalomas kelias:** Pradėkite nuo [savo pirmojo serverio](../01-first-server/README.md);
tada grįžkite į [mokymosi kelią](../README.md#your-learning-path).

Kuriant DI agentą svarbu ne tik generuoti išmanius atsakymus, bet ir suteikti jam galimybę veikti. Čia praverčia Model Context Protocol (MCP) MCP leidžia agentams nuosekliai pasiekti išorinius įrankius ir paslaugas. Įsivaizduokite, kad prijungiate agentą prie įrankių dėžės, kuria jis gali *iš tikrųjų* naudotis.
Tai tik analogija, o ne Microsoft Foundry Toolbox produktas; žr.
[Toolkit, Toolbox ir tilto palyginimas](#toolkit-vs-toolbox-vs-bridge).

Tarkime, prijungiate agentą prie savo skaičiuotuvo MCP serverio. Tuomet agentas gali atlikti matematinius veiksmus gavęs užklausą, pavyzdžiui, „Kiek yra 47 kart 89?“ – nereikia tiesiogiai įrašyti logikos į kodą ar kurti pasirinktinių API.

## Apžvalga

Šioje pamokoje aptariama, kaip prijungti skaičiuotuvo MCP serverį prie agento naudojant
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
kad agentas galėtų atlikti matematinius veiksmus pagal užklausas natūralia kalba.

Microsoft Foundry Toolkit supaprastina generatyvinio
DI programų kūrimą ir testavimą naudojant vietinius ir debesijoje veikiančius modelius.

*Pastaba*: Šiuo metu Toolkit palaiko Python ir TypeScript MCP šablonus.

## Toolkit, Toolbox ir tilto palyginimas

Trys panašūs pavadinimai reiškia skirtingus dalykus
([žodynėlis](../../00-Introduction/glossary.md#foundry-toolkit)).

| Pavadinimas | Kas tai | Kada naudoti | Sužinokite daugiau |
| --- | --- | --- | --- |
| **Foundry Toolkit** | VS Code plėtinys, naudojamas šioje pamokoje | Kai savo rengyklėje kuriate agentus ir MCP serverius | [Toolkit apžvalga](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Valdomas MCP galinis taškas Foundry projekte, skirtas daugeliui įrankių: MCP serveriams, OpenAPI, A2A, žiniatinklio paieškai ir kitiems | Kai keliems agentams reikia vieno centralizuotai valdomo galinio taško; reikalinga Azure (mokami ištekliai) | [Toolbox apžvalga](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP tiltas** | Kurse naudojamas modelis: jūsų pagrindinės programos kodas pateikia Foundry agentui MCP įrankius kaip funkcijų įrankius | Kai norite, kad jūsų kodas patvirtintų ir vykdytų kiekvieną iškvietimą | [5.13 pamoka](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) ir [funkcijų iškvietimas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit gali sugeneruoti pradinį įrankių dėžės kodą. Toolbox įrankis, pažymėtas
`require_approval=always` neblokuoja `tools/call`, todėl jūsų agento kodas turi
[pirmiausia atsiklausti naudotojo](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Pastaba apie protokolą:** Toolbox suderinamumas su MCP 2026-07-28 nebuvo
> išbandytas; šiame kurse jo suderinamumas netvirtinamas. Stebėkite šį klausimą
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Naudoti MCP serverį su Microsoft Foundry Toolkit.
- Nustatyti agento konfigūraciją taip, kad jis galėtų aptikti ir naudoti MCP serverio teikiamus įrankius.
- Naudoti MCP įrankius pasitelkiant natūralią kalbą.

## Veiksmų planas

Bendras veiksmų planas:

- Sukurti agentą ir apibrėžti jo sistemos užklausą.
- Sukurti MCP serverį su skaičiuotuvo įrankiais.
- Prijungti Agent Builder prie MCP serverio.
- Išbandyti, kaip agentas iškviečia įrankius pagal užklausas natūralia kalba.

Puiku, dabar, kai suprantame veiksmų eigą, sukonfigūruokime DI agentą naudoti išorinius įrankius per MCP ir taip išplėskime jo galimybes!

## Būtinos sąlygos

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 ir Microsoft Foundry projektas su įdiegtu modeliu.
  Už modelio užklausas gali būti taikomi mokesčiai.

## Pratimas: serverio naudojimas

Šiame pratime sukursite, paleisite ir patobulinsite DI agentą įrankiais iš
MCP serverio aplinkoje Visual Studio Code, naudodami Microsoft Foundry Toolkit.

### -0- Parengiamasis veiksmas: įtraukite Microsoft Foundry GPT-5.1 dieginį

Sukurkite Microsoft Foundry išteklių, įdiekite **GPT-5.1**, ir įtraukite dieginį
į **My Models**. Rinkdamiesi dieginį peržiūrėkite
[modelių naudojimo nutraukimo tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Atidarykite **Microsoft Foundry Toolkit** iš **Activity Bar**.
1. Skiltyje **Catalog** pasirinkite **Models** ir atidarykite **Model Catalog**. Pasirinkus **Models** atsidaro **Model Catalog** naujame rengyklės skirtuke.
1. Prijunkite savo Microsoft Foundry projektą ir pasirinkite **GPT-5.1** dieginį.
1. Spustelėkite **+ Add** ir įtraukite dieginį į savo **My Models** sąrašą.
1. Juostoje **Activity Bar**, patikrinkite, ar dieginys rodomas sąraše.

### -1- Sukurkite agentą

Naudodami **Agent (Prompt) Builder** galite kurti ir tinkinti savo DI pagrįstus agentus. Šiame skyriuje sukursite naują agentą ir priskirsite jam pokalbiui naudojamą modelį.

1. Atidarykite **Microsoft Foundry Toolkit** iš **Activity Bar**.
1. Skiltyje **Tools** pasirinkite **Agent (Prompt) Builder**. Pasirinkus **Agent (Prompt) Builder** atsidaro **Agent (Prompt) Builder** naujame rengyklės skirtuke.
1. Spustelėkite mygtuką **+ New Agent** . Plėtinys paleis sąrankos vedlį per **Command Palette**.
1. Įveskite pavadinimą **Calculator Agent** ir paspauskite **Enter**.
1. Srityje **Agent (Prompt) Builder**, pasirinkite savo **GPT-5.1** Foundry dieginį.

### -2- Sukurkite agento sistemos užklausą

Sukūrus agento struktūrą, laikas apibrėžti jo savybes ir paskirtį. Šiame skyriuje naudosite funkciją **Generate system prompt** numatytam agento elgesiui aprašyti – šiuo atveju skaičiuotuvo agentui – ir modelis už jus parašys sistemos užklausą.

1. Skiltyje **Prompts** spustelėkite mygtuką **Generate system prompt** . Jis atidaro užklausų kūrimo priemonę, kuri pasitelkia DI agento sistemos užklausai generuoti.
1. Lange **Generate a prompt** įveskite: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Spustelėkite mygtuką **Generate** . Apatiniame dešiniajame kampe pasirodys pranešimas, patvirtinantis, kad sistemos užklausa generuojama. Baigus generuoti, užklausa bus rodoma lauke **System prompt** srityje **Agent (Prompt) Builder**.
1. Peržiūrėkite **System prompt** ir, jei reikia, pakeiskite.

### -3- Sukurkite MCP serverį

Apibrėžus agento sistemos užklausą, kuri nurodo jo elgesį ir atsakymus, laikas suteikti jam praktinių galimybių. Šiame skyriuje sukursite skaičiuotuvo MCP serverį su sudėties, atimties, daugybos ir dalybos įrankiais. Šis serveris leis agentui realiuoju laiku atlikti matematinius veiksmus pagal užklausas natūralia kalba.

![Apatinės Calculator Agent sąsajos dalies Microsoft Foundry Toolkit for Visual Studio Code ekrano nuotrauka.](../../../../translated_images/lt/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit turi MCP serverių kūrimo šablonų.
Skaičiuotuvo MCP serveriui naudosime Python šabloną.

Atlikdami šį vietinį pratimą, palikite serverį susietą su grįžtamosios sąsajos adresu. Nesiųskite neskelbtinų
duomenų užklausose ir nesidalykite prisijungimo duomenimis; modelio teikėjas gauna užklausas.

*Pastaba*: Šiuo metu Toolkit palaiko Python ir TypeScript MCP šablonus.

1. Skiltyje **Tools** srityje **Agent (Prompt) Builder**, spustelėkite mygtuką **+ MCP Server** . Plėtinys paleis sąrankos vedlį per **Command Palette**.
1. Pasirinkite **+ Add Server**.
1. Pasirinkite **Create a New MCP Server**.
1. Pasirinkite **python-weather** kaip šabloną.
1. Pasirinkite **Default folder** kaip MCP serverio šablono įrašymo vietą.
1. Įveskite šį serverio pavadinimą: **Calculator**
1. Atsidarys naujas Visual Studio Code langas. Pasirinkite **Yes, I trust the authors**.
1. Naudodami terminalą (**Terminal** > **New Terminal**), sukurkite virtualiąją aplinką: `python -m venv .venv`
1. Naudodami terminalą, aktyvinkite virtualiąją aplinką:
    1. Windows PowerShell – `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux – `source .venv/bin/activate`
1. Atidarykite **pyproject.toml** ir įsitikinkite, kad `mcp` priklausomybė pririšta prie šioje pamokoje naudojamo 2.x Python SDK: `"mcp[cli]>=2.3.0,<3"`.
1. Naudodami terminalą, įdiekite priklausomybes: `pip install -e .[dev]`
1. Rodinyje **Explorer** juostoje **Activity Bar**, išskleiskite katalogą **src** ir pasirinkite **server.py** , kad atidarytumėte failą rengyklėje.
1. Pakeiskite kodą faile **server.py** toliau pateiktu kodu ir įrašykite:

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

1. Atidarykite **src/\_\_init\_\_.py**. Naudojant mcp 2.x, `host` ir `port` perduodami į `server.run()` , užuot juos nustačius `server.settings`. Jei šablone yra `server.settings.port = port` ir `server.settings.host = "127.0.0.1"`, pašalinkite šias dvi eilutes ir pakeiskite `server.run(...)` iškvietimą toje pačioje šakoje, kad serveris naudotų Streamable HTTP transportą (galinis taškas `/mcp`) vietoj pasenusio SSE transporto:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Atidarykite **.aitk/mcp.json**. Jei serverio įraše naudojamas `"type": "sse"` su URL, kuris baigiasi `/sse`, pakeiskite jį, kad Agent Builder prisijungtų prie Streamable HTTP galinio taško (palikite šablono sugeneruotą serverio pavadinimą ir prievadą):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Paleiskite agentą su skaičiuotuvo MCP serveriu

Dabar, kai agentas turi įrankių, laikas juos panaudoti! Šiame skyriuje pateiksite agentui užklausas, kad išbandytumėte ir patikrintumėte, ar jis naudoja tinkamą skaičiuotuvo MCP serverio įrankį.

![Ekrano nuotrauka, kurioje Calculator Agent iškviečia MCP skaičiuotuvo įrankius Microsoft Foundry Toolkit aplinkoje.](../../../../translated_images/lt/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Skaičiuotuvo MCP serverį paleisite savo vietiniame kompiuteryje. **Agent
Builder** veikia MCP klientas, kuris prie jo prisijungia.

1. Paspauskite `F5` ir pradėkite MCP serverio derinimą. **Agent (Prompt) Builder** atsidarys naujame rengyklės skirtuke. Serverio būsena matoma terminale.
1. Lauke **User prompt** srityje **Agent (Prompt) Builder**, įveskite šią užklausą: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Spustelėkite mygtuką **Run** , kad sugeneruotumėte agento atsakymą.
1. Peržiūrėkite agento atsakymą. Teisingas aritmetinis rezultatas yra **$55**.
1. Patikrinkite įrankių iškvietimų informaciją. Modelis gali pasirinkti kitus įrankius arba atsakyti
   jų nenaudodamas. Naudojant įrankius, veiksmai galėtų būti tokie:
    - Agentas pasirenka įrankius **multiply** ir **subtract** .
    - Atitinkamos `a` ir `b` reikšmės priskiriamos įrankiui **multiply** .
    - Atitinkamos `a` ir `b` reikšmės priskiriamos įrankiui **subtract** .
    - Kiekvieno įrankio atsakymas pateikiamas atitinkamame **Tool Response**.
    - Galutinis modelio rezultatas pateikiamas galutiniame **Model Response**.
1. Pateikite papildomų užklausų, kad toliau išbandytumėte agentą. Esamą užklausą galite pakeisti lauke **User prompt** spustelėję lauką ir įvedę kitą užklausą.
1. Baigę testuoti agentą, galite sustabdyti serverį per **terminalą** paspausdami **CTRL/CMD+C** .

## Trikčių šalinimas

Jei nepavyksta įdiegti priklausomybių, patikrinkite Python versiją ir terminalo
išvestį, tada aktyvinkite virtualiąją aplinką ir bandykite dar kartą. Jei agentas
negali prisijungti, patikrinkite sugeneruotą prievadą ir serverio terminalo išvestį.

## Užduotis

Pabandykite įtraukti papildomą įrankio įrašą į savo **server.py** failą (pvz., grąžinti skaičiaus kvadratinę šaknį). Pateikite papildomų užklausų, kurioms agentui reikėtų naudoti naująjį įrankį (arba esamus įrankius). Būtinai paleiskite serverį iš naujo, kad būtų įkelti naujai pridėti įrankiai.

## Sprendimas

[Sprendimas](./solution/README.md)

## Svarbiausios išvados

Svarbiausios šio skyriaus išvados:

- Microsoft Foundry Toolkit gali naudoti MCP serverius ir jų įrankius.
- Į MCP serverius galite įtraukti naujų įrankių ir taip išplėsti agento galimybes pagal kintančius reikalavimus.
- Microsoft Foundry Toolkit turi MCP serverių šablonų pasirinktiniams įrankiams kurti.

## Pasitikrinkite žinias

Ką turėtumėte padaryti įtraukę įrankį į veikiantį serverį? Paleiskite
serverį iš naujo ir patikrinkite, ar pagrindinė programa aptinka ir iškviečia naująjį įrankį.

## Papildomi ištekliai

- [Microsoft Foundry Toolkit dokumentacija](https://aka.ms/AIToolkit/doc)

## Kas toliau

Grįžkite į [mokymosi kelią](../README.md#your-learning-path) ir tęskite mokymąsi.
pagrindinės pamokos ir saugumo etapas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->