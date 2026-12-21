# Uporaba strežnika z Microsoft Foundry Toolkit za Visual Studio Code

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna; neobvezno. **Predvideni čas:** 45–90 minut, brez
namestitve. **Predpogoj:** [Vaš prvi strežnik](../01-first-server/README.md).

**Neobvezna pot:** Začnite z [vašim prvim strežnikom](../01-first-server/README.md);
nato pa se vrnite na [učno pot](../README.md#your-learning-path).

Pri ustvarjanju agenta UI ne gre le za generiranje pametnih odgovorov, temveč tudi za to, da agentu omogočite izvajanje dejanj. Tu nastopi protokol Model Context Protocol (MCP) MCP agentom omogoča preprost in dosleden dostop do zunanjih orodij in storitev. Predstavljajte si, da agenta priključite na zbirko orodij, ki jih lahko *dejansko* uporablja.
To je le primerjava, ne izdelek Microsoft Foundry Toolbox; glejte
[Toolkit, Toolbox in most – primerjava](#toolkit-vs-toolbox-vs-bridge).

Recimo, da agenta povežete s strežnikom MCP za kalkulator. Nenadoma lahko agent izvaja matematične operacije že na podlagi poziva, kot je »Koliko je 47 krat 89?« – brez potrebe po trdo kodirani logiki ali izdelavi API-jev po meri.

## Pregled

V tej lekciji boste izvedeli, kako povezati strežnik MCP za kalkulator z agentom s pomočjo
[Microsoft Foundry Toolkit za Visual Studio Code](https://aka.ms/AIToolkit),
in agentu omogočiti izvajanje matematičnih operacij prek naravnega jezika.

Microsoft Foundry Toolkit poenostavlja razvoj in preizkušanje generativnih
aplikacij UI z lokalnimi modeli in modeli, gostovanimi v oblaku.

*Opomba*: Toolkit trenutno podpira predloge MCP za Python in TypeScript.

## Toolkit, Toolbox in most – primerjava

Tri podobna poimenovanja imajo različne pomene
([glosar](../../00-Introduction/glossary.md#foundry-toolkit)).

| Ime | Kaj je to | Kdaj ga uporabiti | Več informacij |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Razširitev za VS Code, uporabljena v tej lekciji | Agente in strežnike MCP razvijate v urejevalniku | [Pregled orodja Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Upravljana končna točka MCP v projektu Foundry za različna orodja: strežnike MCP, OpenAPI, A2A, spletno iskanje in drugo | Več agentov potrebuje eno upravljano končno točko; zahteva Azure (plačljive vire) | [Pregled orodja Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Most MCP** | Vzorec iz tečaja: koda gostitelja agentu Foundry ponudi orodja MCP kot funkcijska orodja | Želite, da vaša koda odobri in izvede vsak klic | [Lekcija 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) in [klicanje funkcij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit lahko ustvari začetno kodo za orodje Toolbox. Orodje Toolbox, označeno z
`require_approval=always` ne blokira `tools/call`, zato mora koda vašega agenta
[najprej vprašati uporabnika](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Opomba o protokolu:** Združljivost orodja Toolbox z MCP 2026-07-28 ni bila
> preizkušena; ta tečaj ne trdi, da je združljivost zagotovljena. Spremljajte jo v
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Učni cilji

Ob koncu te lekcije boste znali:

- Uporabiti strežnik MCP z Microsoft Foundry Toolkit.
- Konfigurirati agenta tako, da odkrije in uporablja orodja, ki jih ponuja strežnik MCP.
- Uporabljati orodja MCP prek naravnega jezika.

## Pristop

Takole bomo pristopili k nalogi na splošni ravni:

- Ustvarili bomo agenta in določili njegov sistemski poziv.
- Ustvarili bomo strežnik MCP z orodji za kalkulator.
- Graditelj agentov bomo povezali s strežnikom MCP.
- Preizkusili bomo klicanje orodij agenta prek naravnega jezika.

Odlično, zdaj ko razumemo potek, konfigurirajmo agenta UI, da bo prek MCP uporabljal zunanja orodja in tako razširil svoje zmogljivosti!

## Predpogoji

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit za Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 in projekt Microsoft Foundry z uvedeno namestitvijo modela.
  Zahteve za model lahko povzročijo stroške.

## Vaja: uporaba strežnika

V tej vaji boste z orodji iz
strežnika MCP v okolju Visual Studio Code z Microsoft Foundry Toolkit izdelali, zagnali in izboljšali agenta UI.

### -0- Priprava: dodajte namestitev Microsoft Foundry za GPT-5.1

Ustvarite vir Microsoft Foundry, uvedite **GPT-5.1**, in dodajte namestitev
na seznam **My Models**. Pri izbiri namestitve si oglejte
[urnik ukinjanja modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Odprite **Microsoft Foundry Toolkit** v **stranski vrstici dejavnosti**.
1. V razdelku **Katalog** izberite **Models** za odprtje **kataloga modelov**. Če izberete **Models** se odpre **katalog modelov** na novem zavihku urejevalnika.
1. Povežite svoj projekt Microsoft Foundry in izberite svojo namestitev **GPT-5.1** .
1. Kliknite **+ Add** za dodajanje namestitve na seznam **My Models** .
1. V **stranski vrstici dejavnosti**, preverite, ali je namestitev prikazana na seznamu.

### -1- Ustvarjanje agenta

Graditelj **Agent Prompt Builder (za pozive) omogoča ustvarjanje in prilagajanje lastnih agentov, ki jih poganja UI. V tem razdelku boste ustvarili novega agenta in mu dodelili model, ki bo poganjal pogovor.** za ustvarjanje in prilagajanje lastnih agentov, ki jih poganja UI. V tem razdelku boste ustvarili novega agenta in mu dodelili model, ki bo poganjal pogovor.

1. Odprite **Microsoft Foundry Toolkit** v **stranski vrstici dejavnosti**.
1. V razdelku **Orodja** izberite **Agent Prompt Builder (za pozive) Graditelj**. Če izberete **Agent (Prompt) Builder** se odpre **Agent (Prompt) Builder** na novem zavihku urejevalnika.
1. Kliknite gumb **+ New Agent** . Razširitev bo zagnala čarovnika za nastavitev prek **ukazne palete**.
1. Vnesite ime **Calculator Agent** in pritisnite **Enter**.
1. V **Agent (Prompt) Builder**, izberite svojo uvedbo Foundry za **GPT-5.1** .

### -2- Ustvarjanje sistemskega poziva za agenta

Ko je ogrodje agenta pripravljeno, je čas, da določite njegovo osebnost in namen. V tem razdelku boste uporabili funkcijo **Generate system prompt** za opis predvidenega vedenja agenta – v tem primeru agenta za kalkulator – model pa bo namesto vas sestavil sistemski poziv.

1. V razdelku **Pozivi** kliknite gumb **Generate system prompt** . S tem gumbom se odpre graditelj pozivov, ki z UI ustvari sistemski poziv za agenta.
1. V oknu **Generate a prompt** vnesite naslednje: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Kliknite gumb **Generate** . V spodnjem desnem kotu se prikaže obvestilo, da se sistemski poziv ustvarja. Ko je ustvarjanje poziva končano, se poziv prikaže v polju **System prompt** v graditelju **Agent (Prompt) Builder**.
1. Preglejte **System prompt** in ga po potrebi spremenite.

### -3- Ustvarjanje strežnika MCP

Zdaj, ko ste določili sistemski poziv agenta, ki usmerja njegovo vedenje in odgovore, je čas, da ga opremite s praktičnimi zmogljivostmi. V tem razdelku boste ustvarili strežnik MCP za kalkulator z orodji za izvajanje seštevanja, odštevanja, množenja in deljenja. Ta strežnik bo agentu omogočil izvajanje matematičnih operacij v realnem času kot odgovor na pozive v naravnem jeziku.

![Posnetek zaslona spodnjega dela vmesnika Calculator Agent v Microsoft Foundry Toolkit za Visual Studio Code.](../../../../translated_images/sl/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit vključuje predloge za ustvarjanje strežnikov MCP. Uporabili bomo
predlogo Python za strežnik MCP kalkulatorja.

Pri tej lokalni vaji naj bo strežnik vezan na povratno zanko. V pozive ne pošiljajte občutljivih
podatkov in ne razkrivajte poverilnic; ponudnik modela prejme pozive.

*Opomba*: Toolkit trenutno podpira predloge MCP za Python in TypeScript.

1. V razdelku **Orodja** graditelja **Agent (Prompt) Builder**, kliknite gumb **+ MCP Server** . Razširitev bo zagnala čarovnika za nastavitev prek **ukazne palete**.
1. Izberite **+ Add Server**.
1. Izberite **Create a New MCP Server**.
1. Izberite **python-weather** kot predlogo.
1. Izberite **Default folder** za shranjevanje predloge strežnika MCP.
1. Vnesite naslednje ime strežnika: **Calculator**
1. Odprlo se bo novo okno Visual Studio Code. Izberite **Yes, I trust the authors**.
1. V terminalu (**Terminal** > **New Terminal**)ustvarite navidezno okolje: `python -m venv .venv`
1. V terminalu aktivirajte navidezno okolje:
    1. Windows PowerShell – `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux – `source .venv/bin/activate`
1. Odprite **pyproject.toml** in preverite, ali je `mcp` odvisnost pripeta na Python SDK 2.x, uporabljen v tej lekciji: `"mcp[cli]>=2.3.0,<3"`.
1. V terminalu namestite odvisnosti: `pip install -e .[dev]`
1. V pogledu **Raziskovalec** v **stranski vrstici dejavnosti**, razširite imenik **src** in izberite **server.py** za odprtje datoteke v urejevalniku.
1. Zamenjajte kodo v datoteki **server.py** z naslednjo kodo in jo shranite:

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

1. Odprite **src/\_\_init\_\_.py**. V mcp 2.x se `host` in `port` posredujeta funkciji `server.run()` namesto da bi bila nastavljena v `server.settings`. Če predloga vsebuje `server.settings.port = port` in `server.settings.host = "127.0.0.1"`, odstranite ti dve vrstici in spremenite klic `server.run(...)` v isti veji, da bo strežnik uporabljal prenos Streamable HTTP (končne točke `/mcp`) namesto zastarelega prenosa SSE:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Odprite **.aitk/mcp.json**. Če vnos strežnika uporablja `"type": "sse"` z URL-jem, ki se konča z `/sse`, ga spremenite tako, da se Agent Builder poveže s končno točko Streamable HTTP (ohranite ime strežnika in vrata, ki ju je ustvarila predloga):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Zagon agenta s strežnikom MCP za kalkulator

Zdaj, ko ima vaš agent orodja, je čas, da jih uporabite! V tem razdelku boste agentu pošiljali pozive in preverili, ali uporablja ustrezno orodje strežnika MCP za kalkulator.

![Posnetek zaslona agenta Calculator Agent, ki kliče orodja MCP kalkulatorja v Microsoft Foundry Toolkit.](../../../../translated_images/sl/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Strežnik MCP kalkulatorja boste zagnali v lokalnem računalniku. Graditelj **Agent
Builder** gosti odjemalca MCP, ki se poveže z njim.

1. Pritisnite `F5` za začetek odpravljanja napak v strežniku MCP. Odpre se graditelj **Agent (Prompt) Builder** na novem zavihku urejevalnika. Stanje strežnika je vidno v terminalu.
1. V polje **User prompt** graditelja **Agent (Prompt) Builder**, vnesite naslednji poziv: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Kliknite gumb **Run** za ustvarjanje odgovora agenta.
1. Preglejte izhod agenta. Pravilen aritmetični rezultat je **$55**.
1. Preverite podrobnosti klica orodja. Model lahko izbere drugačna orodja ali odgovori
   brez uporabe orodja. Potek z uporabo orodij bi lahko bil tak:
    - Agent izbere orodji **množenje** in **odštevanje** .
    - Ustrezni vrednosti `a` in `b` sta dodeljeni orodju za **množenje** .
    - Ustrezni vrednosti `a` in `b` sta dodeljeni orodju za **odštevanje** .
    - Odgovor vsakega orodja je prikazan v ustreznem razdelku **Tool Response**.
    - Končni izhod modela je prikazan v zadnjem razdelku **Model Response**.
1. Pošljite dodatne pozive za nadaljnje preizkušanje agenta. Obstoječi poziv lahko spremenite v polju **User prompt** tako, da kliknete polje in zamenjate obstoječi poziv.
1. Ko končate preizkušanje agenta, lahko strežnik zaustavite v **terminalu** tako, da vnesete **CTRL/CMD+C** za izhod.

## Odpravljanje težav

Če namestitev odvisnosti ne uspe, preverite različico Pythona in izhod v
terminalu, nato pa poskusite znova po aktiviranju navideznega okolja. Če se agent
ne more povezati, preverite ustvarjena vrata in izhod strežnika v terminalu.

## Naloga

Poskusite dodati še en vnos orodja v datoteko **server.py** – na primer vrnitev kvadratnega korena števila (na primer: vrni kvadratni koren števila). Pošljite dodatne pozive, zaradi katerih bi moral agent uporabiti novo orodje (ali obstoječa orodja). Ne pozabite znova zagnati strežnika, da naložite nova orodja.

## Rešitev

[Rešitev](./solution/README.md)

## Ključne ugotovitve

Ključne ugotovitve tega poglavja so:

- Microsoft Foundry Toolkit lahko uporablja strežnike MCP in njihova orodja.
- Strežnikom MCP lahko dodajate nova orodja in tako razširite zmogljivosti agenta, da ustreza spreminjajočim se zahtevam.
- Microsoft Foundry Toolkit vključuje predloge strežnikov MCP za ustvarjanje orodij po meri.

## Preverite svoje znanje

Kaj morate storiti, ko dodate orodje v delujoči strežnik? Znova zaženite
strežnik, nato pa preverite, ali gostitelj odkrije in pokliče novo orodje.

## Dodatni viri

- [Dokumentacija Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Kaj sledi

Vrnite se na [učno pot](../README.md#your-learning-path) za nadaljevanje
ključne lekcije in varnostna stopnja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->