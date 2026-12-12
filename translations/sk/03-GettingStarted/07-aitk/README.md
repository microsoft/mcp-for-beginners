# Používanie servera s Microsoft Foundry Toolkit for Visual Studio Code

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník; voliteľné. **Odhadovaný čas:** 45 – 90 minút, bez započítania
nastavenia. **Predpoklad:** [Váš prvý server](../01-first-server/README.md).

**Voliteľná cesta:** Od [vášho prvého servera](../01-first-server/README.md);
a potom sa vráťte na [vzdelávaciu cestu](../README.md#your-learning-path).

Pri vytváraní agenta s umelou inteligenciou nejde len o generovanie inteligentných odpovedí; ide aj o to, aby váš agent mohol vykonávať akcie. Práve na to slúži Model Context Protocol (MCP) . MCP umožňuje agentom jednoducho a konzistentne pristupovať k externým nástrojom a službám. Predstavte si to ako pripojenie agenta k súprave nástrojov, ktorú môže *skutočne* používať.
Ide len o prirovnanie, nie o produkt Microsoft Foundry Toolbox; pozrite si
[Toolkit, Toolbox a most](#toolkit-vs-toolbox-vs-bridge).

Povedzme, že pripojíte agenta k serveru MCP s kalkulačkou. Váš agent zrazu dokáže vykonávať matematické operácie po zadaní výzvy, napríklad „Koľko je 47 krát 89?“ – nemusíte pevne zakódovať logiku ani vytvárať vlastné rozhrania API.

## Prehľad

V tejto lekcii sa dozviete, ako pripojiť server MCP s kalkulačkou k agentovi pomocou
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
a umožniť tak agentovi vykonávať matematické operácie pomocou prirodzeného jazyka.

Microsoft Foundry Toolkit zjednodušuje vývoj a testovanie generatívnych
aplikácií umelej inteligencie s lokálnymi modelmi aj modelmi hostovanými v cloude.

*Poznámka*: Toolkit v súčasnosti podporuje šablóny MCP pre Python a TypeScript.

## Toolkit, Toolbox a most

Tri podobné názvy označujú rôzne veci
([slovník pojmov](../../00-Introduction/glossary.md#foundry-toolkit)).

| Názov | Čo to je | Kedy ho použiť | Ďalšie informácie |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Rozšírenie pre VS Code, ktoré sa používa v tejto lekcii | Vyvíjate agentov a servery MCP v editore | [Prehľad nástroja Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Spravovaný koncový bod MCP v projekte Foundry pre množstvo nástrojov: servery MCP, OpenAPI, A2A, vyhľadávanie na webe a ďalšie | Viacerí agenti potrebujú jeden spravovaný koncový bod; vyžaduje Azure (platené zdroje) | [Prehľad nástroja Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Most MCP** | Vzor používaný v kurze: kód hostiteľa poskytuje nástroje MCP agentovi Foundry ako funkčné nástroje | Chcete, aby váš kód schvaľoval a vykonával každé volanie | [Lekcia 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) a [volanie funkcií](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit dokáže vytvoriť základný kód pre toolbox. Nástroj Toolbox označený ako
`require_approval=always` neblokuje `tools/call`, preto musí kód vášho agenta
[najprv požiadať používateľa](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Poznámka k protokolu:** Kompatibilita nástroja Toolbox s MCP 2026-07-28 nebola
> otestovaná; tento kurz neposkytuje žiadne tvrdenia o kompatibilite. Sledujte to v
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Používať server MCP pomocou Microsoft Foundry Toolkit.
- Nakonfigurovať agenta tak, aby dokázal vyhľadávať a používať nástroje poskytované serverom MCP.
- Používať nástroje MCP prostredníctvom prirodzeného jazyka.

## Postup

Tu je stručný prehľad postupu, ktorý použijeme:

- Vytvoríme agenta a definujeme jeho systémovú výzvu.
- Vytvoríme server MCP s nástrojmi kalkulačky.
- Pripojíme Agent Builder k serveru MCP.
- Otestujeme vyvolanie nástrojov agentom prostredníctvom prirodzeného jazyka.

Výborne, teraz keď poznáme postup, nakonfigurujme agenta s umelou inteligenciou tak, aby prostredníctvom MCP využíval externé nástroje a rozšíril tak svoje možnosti!

## Predpoklady

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 a projekt Microsoft Foundry s nasadeným modelom.
  Požiadavky na model môžu byť spoplatnené.

## Cvičenie: Používanie servera

V tomto cvičení vytvoríte, spustíte a vylepšíte agenta s umelou inteligenciou pomocou nástrojov zo
servera MCP vo Visual Studio Code s použitím Microsoft Foundry Toolkit.

### -0- Prípravný krok: pridanie nasadenia Microsoft Foundry GPT-5.1

Vytvorte prostriedok Microsoft Foundry, nasaďte **GPT-5.1**, a pridajte nasadenie
do **My Models**. Pri výbere nasadenia si pozrite
[plán vyraďovania modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Otvorte **Microsoft Foundry Toolkit** na **paneli aktivít**.
1. V časti **Katalóg** vyberte **Modely** a otvorte tak **Katalóg modelov**. Výberom položky **Modely** sa otvorí **Katalóg modelov** na novej karte editora.
1. Pripojte svoj projekt Microsoft Foundry a vyberte nasadenie **GPT-5.1** .
1. Kliknutím na tlačidlo **+ Pridať** pridajte nasadenie do zoznamu **My Models** .
1. Na **paneli aktivít**, skontrolujte, či sa nasadenie zobrazuje v zozname.

### -1- Vytvorenie agenta

Nástroj **Agent (Prompt) Builder** vám umožňuje vytvárať a prispôsobovať vlastných agentov s umelou inteligenciou. V tejto časti vytvoríte nového agenta a priradíte mu model, ktorý bude poháňať konverzáciu.

1. Otvorte **Microsoft Foundry Toolkit** na **paneli aktivít**.
1. V časti **Nástroje** vyberte **Agent (Prompt) Builder**. Výberom položky **Agent (Prompt) Builder** sa otvorí **Agent (Prompt) Builder** na novej karte editora.
1. Kliknite na tlačidlo **+ New Agent** . Rozšírenie spustí sprievodcu nastavením prostredníctvom **palety príkazov**.
1. Zadajte názov **Calculator Agent** a stlačte kláves **Enter**.
1. V nástroji **Agent (Prompt) Builder**, vyberte nasadenie Foundry **GPT-5.1** .

### -2- Vytvorenie systémovej výzvy pre agenta

Po vytvorení základnej štruktúry agenta je čas definovať jeho osobnosť a účel. V tejto časti použijete funkciu **Generate system prompt** na opísanie zamýšľaného správania agenta – v tomto prípade agenta kalkulačky – a model za vás vytvorí systémovú výzvu.

1. V časti **Výzvy** kliknite na tlačidlo **Generate system prompt** . Toto tlačidlo otvorí nástroj na tvorbu výziev, ktorý pomocou umelej inteligencie vygeneruje systémovú výzvu pre agenta.
1. V okne **Generate a prompt** zadajte nasledujúce: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Kliknite na tlačidlo **Generovať** . V pravom dolnom rohu sa zobrazí oznámenie, že sa generuje systémová výzva. Po dokončení generovania sa výzva zobrazí v poli **System prompt** nástroja **Agent (Prompt) Builder**.
1. Skontrolujte **System prompt** a v prípade potreby ho upravte.

### -3- Vytvorenie servera MCP

Teraz, keď ste definovali systémovú výzvu agenta, ktorá usmerňuje jeho správanie a odpovede, je čas vybaviť ho praktickými funkciami. V tejto časti vytvoríte server MCP s kalkulačkou a nástrojmi na sčítanie, odčítanie, násobenie a delenie. Tento server umožní agentovi vykonávať matematické operácie v reálnom čase na základe výziev v prirodzenom jazyku.

![Snímka obrazovky spodnej časti rozhrania Calculator Agent v nástroji Microsoft Foundry Toolkit for Visual Studio Code.](../../../../translated_images/sk/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit obsahuje šablóny na vytváranie serverov MCP. Použijeme
šablónu Python pre server MCP s kalkulačkou.

Počas tohto lokálneho cvičenia ponechajte server naviazaný na loopback. Do výziev neposielajte citlivé
údaje ani nezdieľajte prihlasovacie údaje; poskytovateľ modelu dostáva výzvy.

*Poznámka*: Toolkit v súčasnosti podporuje šablóny MCP pre Python a TypeScript.

1. V časti **Nástroje** nástroja **Agent (Prompt) Builder**, kliknite na tlačidlo **+ MCP Server** . Rozšírenie spustí sprievodcu nastavením prostredníctvom **palety príkazov**.
1. Vyberte **+ Add Server**.
1. Vyberte **Create a New MCP Server**.
1. Vyberte **python-weather** ako šablónu.
1. Vyberte **Default folder** na uloženie šablóny servera MCP.
1. Zadajte pre server nasledujúci názov: **Calculator**
1. Otvorí sa nové okno Visual Studio Code. Vyberte možnosť **Yes, I trust the authors**.
1. Pomocou terminálu (**Terminál** > **New Terminal**)vytvorte virtuálne prostredie: `python -m venv .venv`
1. Pomocou terminálu aktivujte virtuálne prostredie:
    1. Windows PowerShell – `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux – `source .venv/bin/activate`
1. Otvorte **pyproject.toml** a skontrolujte, či je verzia závislosti pripnutá k súprave Python SDK verzie 2.x používanej v tejto lekcii: `mcp` závislosť `"mcp[cli]>=2.3.0,<3"`.
1. Pomocou terminálu nainštalujte závislosti: `pip install -e .[dev]`
1. V zobrazení **Prieskumník** na **paneli aktivít**, rozbaľte priečinok **src** a vyberte súbor **server.py** , aby ste ho otvorili v editore.
1. Nahraďte kód v súbore **server.py** nasledujúcim kódom a uložte ho:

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

1. Otvorte **src/\_\_init\_\_.py**. V mcp 2.x sa `host` a `port` odovzdávajú do `server.run()` namiesto toho, aby sa nastavovali v `server.settings`. Ak šablóna obsahuje `server.settings.port = port` a `server.settings.host = "127.0.0.1"`, odstráňte tieto dva riadky a upravte volanie `server.run(...)` v tej istej vetve tak, aby server používal prenos Streamable HTTP (koncový bod `/mcp`) namiesto zastaraného prenosu SSE:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Otvorte **.aitk/mcp.json**. Ak položka servera používa `"type": "sse"` s adresou URL končiacou na `/sse`, upravte ju tak, aby sa Agent Builder pripájal ku koncovému bodu Streamable HTTP (názov servera a port ponechajte vygenerované šablónou):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Spustenie agenta so serverom MCP s kalkulačkou

Teraz, keď má váš agent k dispozícii nástroje, je čas ich použiť! V tejto časti budete agentovi zadávať výzvy a testovať, či využíva vhodný nástroj zo servera MCP s kalkulačkou.

![Snímka obrazovky agenta Calculator Agent, ktorý v nástroji Microsoft Foundry Toolkit vyvoláva nástroje MCP kalkulačky.](../../../../translated_images/sk/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Server MCP s kalkulačkou spustíte na svojom lokálnom počítači. Nástroj **Agent
Builder** hostí klienta MCP, ktorý sa k nemu pripája.

1. Stlačením `F5` spustite ladenie servera MCP. Nástroj **Agent (Prompt) Builder** sa otvorí na novej karte editora. Stav servera sa zobrazuje v termináli.
1. Do poľa **User prompt** nástroja **Agent (Prompt) Builder**, zadajte nasledujúcu výzvu: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Kliknutím na tlačidlo **Spustiť** vygenerujte odpoveď agenta.
1. Skontrolujte výstup agenta. Správny výsledok výpočtu je **$55**.
1. Skontrolujte podrobnosti volania nástrojov. Model môže zvoliť iné nástroje alebo odpovedať
   bez použitia nástroja. Spustenie s použitím nástrojov môže prebiehať takto:
    - Agent vyberie nástroje **násobenia** a **odčítania** .
    - Príslušné hodnoty `a` a `b` sa priradia nástroju **násobenia** .
    - Príslušné hodnoty `a` a `b` sa priradia nástroju **odčítania** .
    - Odpoveď každého nástroja sa zobrazí v príslušnej časti **Tool Response**.
    - Konečný výstup modelu sa zobrazí v záverečnej časti **Model Response**.
1. Zadávajte ďalšie výzvy a pokračujte v testovaní agenta. Existujúcu výzvu môžete upraviť v poli **User prompt** kliknutím do poľa a nahradením existujúcej výzvy.
1. Po dokončení testovania agenta môžete server zastaviť v **termináli** zadaním **CTRL/CMD+C** a ukončiť ho.

## Riešenie problémov

Ak sa inštalácia závislostí nepodarí, skontrolujte verziu Pythonu a výstup
terminálu a potom po aktivácii virtuálneho prostredia skúste inštaláciu znova. Ak sa agentovi
nepodarí pripojiť, skontrolujte vygenerovaný port a výstup terminálu servera.

## Zadanie

Skúste do servera pridať ďalšiu položku nástroja **server.py** súbor (napr.: vrátiť druhú odmocninu čísla). Zadajte ďalšie výzvy, pri ktorých bude agent musieť využívať váš nový nástroj (alebo existujúce nástroje). Nezabudnite server reštartovať, aby sa načítali novo pridané nástroje.

## Riešenie

[Riešenie](./solution/README.md)

## Kľúčové poznatky

Z tejto kapitoly vyplývajú tieto hlavné poznatky:

- Microsoft Foundry Toolkit dokáže používať servery MCP a ich nástroje.
- Do serverov MCP môžete pridávať nové nástroje a rozširovať tak možnosti agenta podľa meniacich sa požiadaviek.
- Microsoft Foundry Toolkit obsahuje šablóny serverov MCP na vytváranie vlastných nástrojov.

## Overte si svoje vedomosti

Čo treba urobiť po pridaní nástroja na spustený server? Reštartujte
server a potom skontrolujte, či hostiteľ nový nástroj nájde a vyvolá.

## Ďalšie zdroje

- [Dokumentácia k Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Čo ďalej

Vráťte sa na [vzdelávaciu cestu](../README.md#your-learning-path) a pokračujte v
kľúčové lekcie a bezpečnostná fáza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->