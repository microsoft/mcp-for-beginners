# Serveri kasutamine Microsoft Foundry Toolkitiga Visual Studio Code’is

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja; valikuline. **Eeldatav kestus:** 45–90 minutit, millele lisandub
häälestusaeg. **Eeltingimus:** [Sinu esimene server](../01-first-server/README.md).

**Valikuline õpitee:** Alusta [oma esimese serveriga](../01-first-server/README.md);
ja naase seejärel [õpitee juurde](../README.md#your-learning-path).

Tehisintellektiagendi loomisel pole asi ainult nutikate vastuste genereerimises; oluline on anda agendile ka võimalus tegutseda. Siin tulebki mängu mudeli konteksti protokoll (MCP) . MCP võimaldab agentidel välistele tööriistadele ja teenustele ühtsel viisil juurde pääseda. Mõtle sellest kui agendi ühendamisest tööriistakastiga, mida ta saab *päriselt* kasutada.
See on ainult võrdlus, mitte Microsoft Foundry Toolboxi toode; vt
[Toolkit, Toolbox ja sild](#toolkit-vs-toolbox-vs-bridge).

Oletame, et ühendad agendi kalkulaatori MCP-serveriga. Järsku saab agent teha matemaatilisi tehteid pelgalt sellise viiba peale nagu „Kui palju on 47 korda 89?” — loogikat pole vaja koodi sisse kirjutada ega kohandatud API-sid luua.

## Ülevaade

Selles õppetunnis käsitletakse kalkulaatori MCP-serveri ühendamist agendiga, kasutades
[Microsoft Foundry Toolkitit Visual Studio Code’i jaoks](https://aka.ms/AIToolkit),
nii et agent saab loomuliku keele abil matemaatilisi tehteid teha.

Microsoft Foundry Toolkit lihtsustab generatiivsete
tehisintellektirakenduste arendamist ja katsetamist kohalike ning pilves majutatavate mudelitega.

*Märkus*: Toolkit toetab praegu Pythoni ja TypeScripti MCP-malle.

## Toolkit, Toolbox ja sild

Kolm sarnast nime tähistavad eri asju
([sõnastik](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nimi | Mis see on | Millal kasutada | Lisateave |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Visual Studio Code’i laiendus, mida selles õppetunnis kasutatakse | Arendad agente ja MCP-servereid koodiredaktoris | [Toolkiti ülevaade](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Hallatav MCP-lõpp-punkt Foundry projektis paljude tööriistade jaoks: MCP-serverid, OpenAPI, A2A, veebiotsing ja muu | Mitu agenti vajab üht hallatud lõpp-punkti; nõuab Azure’it (tasulised ressursid) | [Toolboxi ülevaade](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP-sild** | Kursuse muster: hosti kood pakub Foundry agendile MCP-tööriistu funktsioonitööriistadena | Soovid, et sinu kood kiidaks iga kutse heaks ja käivitaks selle | [Õppetund 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) ja [funktsiooni kutsumine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit saab luua tööriistakasti lähtekoodi. Tööriistakasti tööriist, millel on märge
`require_approval=always` ei blokeeri `tools/call`, seega peab agendi kood
[küsima esmalt kasutajalt](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protokolli märkus:** Toolboxi ühilduvust MCP 2026-07-28-ga ei ole
> testitud; see kursus ei väida, et need ühilduvad. Jälgi seda teemas
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Õpieesmärgid

Selle õppetunni lõpuks oskad teha järgmist:

- Kasutada MCP-serverit Microsoft Foundry Toolkitiga.
- Seadistada agendi konfiguratsiooni nii, et see leiaks MCP-serveri pakutavad tööriistad üles ja kasutaks neid.
- Kasutada MCP-tööriistu loomuliku keele abil.

## Lähenemisviis

Kõrgtasemel tuleb toimida järgmiselt:

- Loo agent ja määra selle süsteemiviip.
- Loo kalkulaatoritööriistadega MCP-server.
- Ühenda Agent Builder MCP-serveriga.
- Katseta agendi tööriistakutseid loomuliku keele abil.

Suurepärane, nüüd kui voog on selge, seadistame tehisintellektiagendi kasutama MCP kaudu väliseid tööriistu ja suurendame nii selle võimalusi!

## Eeltingimused

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit Visual Studio Code’i jaoks](https://aka.ms/AIToolkit)
- Python 3.13.17 ja Microsoft Foundry projekt koos mudeli juurutusega.
  Mudeli päringutega võivad kaasneda tasud.

## Harjutus: serveri kasutamine

Selles harjutuses lood, käivitad ja täiendad tööriistadega tehisintellektiagendi, kasutades
Visual Studio Code’is olevat MCP-serverit ja Microsoft Foundry Toolkitit.

### -0- Eeltoiming: lisa Microsoft Foundry GPT-5.1 juurutus

Loo Microsoft Foundry ressurss, juuruta **GPT-5.1**, ja lisa juurutus
loendisse **My Models**. Juurutuse valimisel vaata üle
[mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Ava **Microsoft Foundry Toolkit** jaotisest **Activity Bar**.
1. Jaotises **Catalog** vali **Models** et avada **Model Catalog**. Kui valid **Models** , avaneb **Model Catalog** uuel redaktori vahekaardil.
1. Ühenda oma Microsoft Foundry projekt ja vali **GPT-5.1** juurutus.
1. Klõpsa nupul **+ Add** , et lisada juurutus loendisse **My Models** .
1. Jaotises **Activity Bar**, veendu, et juurutus oleks loendis.

### -1- Agendi loomine

Tööriist **Agent (Prompt) Builder** võimaldab luua ja kohandada oma tehisintellektil põhinevaid agente. Selles jaotises lood uue agendi ja määrad mudeli, mis vestlust toetab.

1. Ava **Microsoft Foundry Toolkit** jaotisest **Activity Bar**.
1. Jaotises **Tools** vali **Agent (Prompt) Builder**. Kui valid **Agent (Prompt) Builder** , avaneb **Agent (Prompt) Builder** uuel redaktori vahekaardil.
1. Klõpsa nupul **+ New Agent** . Laiendus käivitab häälestusviisardi käsupaleti kaudu **Command Palette**.
1. Sisesta nimi **Calculator Agent** ja vajuta klahvi **Enter**.
1. Jaotises **Agent (Prompt) Builder**, vali oma **GPT-5.1** Foundry juurutus.

### -2- Agendi süsteemiviiba loomine

Nüüd, kui agendi põhistruktuur on loodud, on aeg määratleda selle iseloom ja eesmärk. Selles jaotises kasutad funktsiooni **Generate system prompt** agendi kavandatud käitumise kirjeldamiseks — antud juhul on tegu kalkulaatoriagendiga — ning lased mudelil süsteemiviiba sinu eest koostada.

1. Jaotises **Prompts** klõpsa nupul **Generate system prompt** . See nupp avab viibakoosturi, mis kasutab tehisintellekti agendi süsteemiviiba loomiseks.
1. Aknas **Generate a prompt** sisesta järgmine tekst: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Klõpsa nupul **Generate** . Paremas allnurgas kuvatakse teatis, mis kinnitab, et süsteemiviipa luuakse. Kui viiba loomine on lõppenud, ilmub see väljale **System prompt** jaotises **Agent (Prompt) Builder**.
1. Vaata üle **System prompt** ja vajaduse korral muuda seda.

### -3- MCP-serveri loomine

Nüüd, kui oled määratlenud agendi käitumist ja vastuseid suunava süsteemiviiba, on aeg anda agendile praktilised võimalused. Selles jaotises lood kalkulaatori MCP-serveri tööriistadega liitmise, lahutamise, korrutamise ja jagamise jaoks. See server võimaldab agendil loomuliku keele viipadele vastuseks teha reaalajas matemaatilisi tehteid.

![Microsoft Foundry Toolkiti kasutajaliidese alumise osa kuvatõmmis Visual Studio Code’is, kus on näha Calculator Agent.](../../../../translated_images/et/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit sisaldab MCP-serverite loomise malle. Kasutame
kalkulaatori MCP-serveri jaoks Pythoni malli.

Hoia server selles kohalikus harjutuses seotuna loopback-aadressiga. Ära saada viipades tundlikke
andmeid ega jaga mandaate; mudelipakkuja saab viibad kätte.

*Märkus*: Toolkit toetab praegu Pythoni ja TypeScripti MCP-malle.

1. Jaotises **Tools** jaotises **Agent (Prompt) Builder**, klõpsa nupul **+ MCP Server** . Laiendus käivitab häälestusviisardi käsupaleti kaudu **Command Palette**.
1. Vali **+ Add Server**.
1. Vali **Create a New MCP Server**.
1. Vali **python-weather** malliks.
1. Vali **Default folder** MCP-serveri malli salvestamiseks.
1. Sisesta serverile järgmine nimi: **Calculator**
1. Avaneb uus Visual Studio Code’i aken. Vali **Yes, I trust the authors**.
1. Loo terminalis (**Terminal** > **New Terminal**)virtuaalkeskkond: `python -m venv .venv`
1. Aktiveeri virtuaalkeskkond terminalis:
    1. Windows PowerShell – `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux – `source .venv/bin/activate`
1. Ava fail **pyproject.toml** ja veendu, et `mcp` sõltuvus oleks selles õppetunnis kasutatava 2.x Pythoni SDK versiooniga lukustatud: `"mcp[cli]>=2.3.0,<3"`.
1. Paigalda sõltuvused terminalis: `pip install -e .[dev]`
1. Vaates **Explorer** jaotises **Activity Bar**, laienda kataloogi **src** ja vali fail **server.py** et see redaktoris avada.
1. Asenda faili **server.py** kood järgmisega ja salvesta fail:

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

1. Ava fail **src/\_\_init\_\_.py**. Mcp 2.x-is antakse `host` ja `port` edasi funktsioonile `server.run()` selle asemel, et määrata need atribuudile `server.settings`. Kui mall sisaldab `server.settings.port = port` ja `server.settings.host = "127.0.0.1"`, eemalda need kaks rida ja muuda samas harus olevat `server.run(...)` kutset, et server kasutaks Streamable HTTP transporti (lõpp-punkti `/mcp`) aegunud SSE transpordi asemel:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Ava fail **.aitk/mcp.json**. Kui serverikirje kasutab `"type": "sse"` URL-iga, mis lõpeb väärtusega `/sse`, muuda seda nii, et Agent Builder ühenduks Streamable HTTP lõpp-punktiga (säilita malli loodud serveri nimi ja port):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Agendi käivitamine kalkulaatori MCP-serveriga

Nüüd, kui agendil on tööriistad, on aeg need kasutusele võtta! Selles jaotises saadad agendile viipasid, et katsetada ja kontrollida, kas agent kasutab kalkulaatori MCP-serverist sobivat tööriista.

![Kuvatõmmis Calculator Agentist, mis kutsub Microsoft Foundry Toolkitis välja MCP kalkulaatoritööriistu.](../../../../translated_images/et/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Käivitad kalkulaatori MCP-serveri oma kohalikus arvutis. Agendi **Agent
Builder** majutab MCP-klienti, mis sellega ühenduse loob.

1. Vajuta `F5` MCP-serveri silumise alustamiseks. Aken **Agent (Prompt) Builder** avaneb uuel redaktori vahekaardil. Serveri olek on terminalis nähtav.
1. Väljal **User prompt** jaotises **Agent (Prompt) Builder**, sisesta järgmine viip: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Klõpsa nupul **Run** agendi vastuse genereerimiseks.
1. Vaata agendi väljund üle. Õige aritmeetiline tulemus on **$55**.
1. Kontrolli tööriistakutse üksikasju. Mudel võib valida teised tööriistad või vastata
   tööriista kasutamata. Tööriistapõhine käivitus võib kulgeda näiteks nii:
    - Agent valib tööriistad **multiply** ja **subtract** .
    - Vastavad `a` ja `b` väärtused määratakse tööriistale **multiply** .
    - Vastavad `a` ja `b` väärtused määratakse tööriistale **subtract** .
    - Iga tööriista vastus kuvatakse vastavas jaotises **Tool Response**.
    - Mudeli lõplik väljund kuvatakse viimases jaotises **Model Response**.
1. Saada agendi täiendavaks katsetamiseks veel viipasid. Olemasolevat viipa saad muuta väljal **User prompt** klõpsates väljale ja asendades olemasoleva viiba.
1. Kui oled agendi katsetamise lõpetanud, saad serveri peatada **terminalis** sisestades **CTRL/CMD+C** väljumiseks.

## Tõrkeotsing

Kui sõltuvuste installimine nurjub, kontrolli Pythoni versiooni ja terminali
väljundit ning proovi pärast virtuaalkeskkonna aktiveerimist uuesti. Kui agent ei
saa ühendust luua, kontrolli loodud porti ja serveri terminaliväljundit.

## Ülesanne

Proovi lisada oma faili **server.py** veel üks tööriistakirje (nt tagastada arvu ruutjuur). Saada täiendavaid viipasid, mis nõuavad agendilt uue tööriista kasutamist (või olemasolevate tööriistade kasutamist). Ära unusta serverit taaskäivitada, et lisatud tööriistad laaditaks.

## Lahendus

[Lahendus](./solution/README.md)

## Põhipunktid

Selle peatüki põhipunktid on järgmised:

- Microsoft Foundry Toolkit saab kasutada MCP-servereid ja nende tööriistu.
- MCP-serveritele saab lisada uusi tööriistu, et laiendada agendi võimalusi ja vastata muutuvatele vajadustele.
- Microsoft Foundry Toolkit sisaldab MCP-serverite malle kohandatud tööriistade loomiseks.

## Kontrolli oma teadmisi

Mida tuleks teha pärast tööriista lisamist töötavale serverile? Taaskäivita
server ja kontrolli seejärel, kas host leiab uue tööriista üles ja kutsub selle välja.

## Lisaressursid

- [Microsoft Foundry Toolkiti dokumentatsioon](https://aka.ms/AIToolkit/doc)

## Mis järgmiseks?

Naase [õpitee juurde](../README.md#your-learning-path) jätkamiseks
põhiõppetunnid ja turbeetapp.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->