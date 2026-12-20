# Používanie servera s Microsoft Foundry Toolkit for Visual Studio Code

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník; voliteľné. **Odhadovaný čas:** 45 – 90 minút, bez započítania
nastavenia. **Predpoklad:** [Váš prvý server](../01-first-server/README.md).

**Voliteľná cesta:** Začnite lekciou [Váš prvý server](../01-first-server/README.md);
a potom sa vráťte na [vzdelávaciu cestu](../README.md#your-learning-path).

Pri vytváraní agenta s umelou inteligenciou nejde len o generovanie inteligentných odpovedí; ide aj o to, aby váš agent dokázal konať. A práve tu prichádza na scénu Model Context Protocol (MCP) MCP umožňuje agentom jednoduchý a jednotný prístup k externým nástrojom a službám. Predstavte si to ako pripojenie agenta k súprave nástrojov, ktoré môže *naozaj* používať.
Je to iba prirovnanie, nie produkt Microsoft Foundry Toolbox; pozrite si
[Toolkit, Toolbox a most](#toolkit-vs-toolbox-vs-bridge).

Predstavte si, že pripojíte agenta ku kalkulačkovému serveru MCP. Agent zrazu dokáže vykonávať matematické operácie po zadaní pokynu, napríklad „Koľko je 47 krát 89?“ – bez nutnosti pevne zakódovať logiku alebo vytvárať vlastné rozhrania API.

## Prehľad

Táto lekcia vysvetľuje, ako pripojiť kalkulačkový server MCP k agentovi pomocou nástroja
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
a umožniť tak agentovi vykonávať matematické operácie prostredníctvom prirodzeného jazyka.

Microsoft Foundry Toolkit zjednodušuje vývoj a testovanie generatívnych
aplikácií umelej inteligencie s lokálnymi modelmi aj modelmi hostovanými v cloude.

*Poznámka*: Toolkit v súčasnosti podporuje šablóny MCP pre Python a TypeScript.

## Toolkit, Toolbox a most

Tri podobné názvy označujú rôzne veci
([v slovníku pojmov](../../00-Introduction/glossary.md#foundry-toolkit)).

| Názov | Čo to je | Kedy ho použiť | Ďalšie informácie |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Rozšírenie VS Code používané v tejto lekcii | Agenty a servery MCP vyvíjate v editore | [Prehľad nástroja Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Spravovaný koncový bod MCP v projekte Foundry pre mnohé nástroje: servery MCP, OpenAPI, A2A, vyhľadávanie na webe a ďalšie | Viacero agentov potrebuje jeden spravovaný koncový bod; vyžaduje Azure (platené prostriedky) | [Prehľad nástroja Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Most MCP** | Vzor z kurzu: hostiteľský kód sprístupňuje nástroje MCP agentovi Foundry ako funkčné nástroje | Chcete, aby váš kód schvaľoval a vykonával každé volanie | [Lekcia 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) a [volanie funkcií](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit dokáže vytvoriť kostru úvodného kódu pre toolbox. Nástroj Toolbox označený ako
`require_approval=always` neblokuje `tools/call`, takže kód vášho agenta musí
[najprv požiadať používateľa](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Poznámka k protokolu:** Kompatibilita Toolboxu s MCP 2026-07-28 nebola
> otestovaná; tento kurz netvrdí, že sú kompatibilné. Sledujte to v
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ciele vzdelávania

Po dokončení tejto lekcie budete vedieť:

- Používať server MCP pomocou nástroja Microsoft Foundry Toolkit.
- Nakonfigurovať agenta tak, aby vyhľadával a používal nástroje poskytované serverom MCP.
- Používať nástroje MCP prostredníctvom prirodzeného jazyka.

## Postup

Tu je všeobecný postup, ktorý použijeme:

- Vytvorenie agenta a definovanie jeho systémovej výzvy.
- Vytvorenie servera MCP s nástrojmi kalkulačky.
- Pripojenie nástroja Agent Builder k serveru MCP.
- Otestovanie vyvolania nástrojov agentom prostredníctvom prirodzeného jazyka.

Výborne, teraz, keď rozumieme postupu, nakonfigurujme agenta s umelou inteligenciou tak, aby využíval externé nástroje prostredníctvom MCP a rozšíril tak svoje možnosti!

## Požiadavky

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 a projekt Microsoft Foundry s nasadeným modelom.
  Používanie modelu môže byť spoplatnené.

## Cvičenie: Použitie servera

V tomto cvičení vytvoríte, spustíte a rozšírite agenta s nástrojmi zo
servera MCP vo Visual Studio Code pomocou nástroja Microsoft Foundry Toolkit.

### -0- Prípravný krok: pridajte nasadenie Microsoft Foundry GPT-5.1

Vytvorte prostriedok Microsoft Foundry, nasaďte **GPT-5.1**, a pridajte nasadenie
do zoznamu **Moje modely**. Pri výbere nasadenia si pozrite
[plán ukončovania podpory modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Otvorte **Microsoft Foundry Toolkit** na **paneli Aktivita**.
1. V časti **Katalóg** vyberte **Modely** a otvorte tak **Katalóg modelov**. Výberom položky **Modely** otvoríte **Katalóg modelov** na novej karte editora.
1. Pripojte svoj projekt Microsoft Foundry a vyberte nasadenie **GPT-5.1** .
1. Kliknutím na tlačidlo **+ Pridať** pridáte nasadenie do zoznamu **Moje modely** .
1. Na **paneli Aktivita**, skontrolujte, či sa nasadenie zobrazuje v zozname.

### -1- Vytvorenie agenta

Nástroj **Agent (Prompt) Builder** umožňuje vytvárať a prispôsobovať vlastných agentov s umelou inteligenciou. V tejto časti vytvoríte nového agenta a priradíte mu model, ktorý bude poháňať konverzáciu.

1. Otvorte **Microsoft Foundry Toolkit** na **paneli Aktivita**.
1. V časti **Nástroje** vyberte **Agent (Prompt) Builder**. Výberom položky **Agent (Prompt) Builder** otvoríte **Agent (Prompt) Builder** na novej karte editora.
1. Kliknite na tlačidlo **+ Nový agent** . Rozšírenie spustí sprievodcu nastavením prostredníctvom **palety príkazov**.
1. Zadajte názov **Calculator Agent** a stlačte kláves **Enter**.
1. V nástroji **Agent (Prompt) Builder**, vyberte svoje nasadenie **GPT-5.1** Foundry.

### -2- Vytvorenie systémovej výzvy pre agenta

Po vytvorení kostry agenta je čas definovať jeho osobnosť a účel. V tejto časti použijete funkciu **Generovať systémovú výzvu** na opísanie zamýšľaného správania agenta – v tomto prípade kalkulačkového agenta – a necháte model, aby za vás vytvoril systémovú výzvu.

1. V časti **Výzvy** kliknite na tlačidlo **Generovať systémovú výzvu** . Toto tlačidlo otvorí nástroj na tvorbu výziev, ktorý pomocou umelej inteligencie vygeneruje systémovú výzvu pre agenta.
1. V okne **Generovať výzvu** zadajte nasledujúce: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Kliknite na tlačidlo **Generovať** . V pravom dolnom rohu sa zobrazí oznámenie potvrdzujúce generovanie systémovej výzvy. Po dokončení generovania sa výzva zobrazí v poli **Systémová výzva** nástroja **Agent (Prompt) Builder**.
1. Skontrolujte **systémovú výzvu** a v prípade potreby ju upravte.

### -3- Vytvorenie servera MCP

Teraz, keď ste definovali systémovú výzvu agenta, ktorá usmerňuje jeho správanie a odpovede, je čas vybaviť ho praktickými funkciami. V tejto časti vytvoríte kalkulačkový server MCP s nástrojmi na sčítanie, odčítanie, násobenie a delenie. Tento server umožní agentovi vykonávať matematické operácie v reálnom čase na základe pokynov v prirodzenom jazyku.

![Snímka obrazovky dolnej časti rozhrania Calculator Agent v nástroji Microsoft Foundry Toolkit for Visual Studio Code.](../../../../translated_images/sk/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit obsahuje šablóny na vytváranie serverov MCP. Použijeme
šablónu Python pre kalkulačkový server MCP.

V tomto lokálnom cvičení ponechajte server naviazaný na loopback. Neposielajte citlivé
údaje vo výzvach ani nezdieľajte poverenia; poskytovateľ modelu dostáva výzvy.

*Poznámka*: Toolkit v súčasnosti podporuje šablóny MCP pre Python a TypeScript.

1. V časti **Nástroje** nástroja **Agent (Prompt) Builder**, kliknite na tlačidlo **+ Server MCP** . Rozšírenie spustí sprievodcu nastavením prostredníctvom **palety príkazov**.
1. Vyberte **+ Pridať server**.
1. Vyberte **Vytvoriť nový server MCP**.
1. Vyberte **python-weather** ako šablónu.
1. Vyberte **Predvolený priečinok** na uloženie šablóny servera MCP.
1. Zadajte nasledujúci názov servera: **Calculator**
1. Otvorí sa nové okno Visual Studio Code. Vyberte možnosť **Áno, dôverujem autorom**.
1. V termináli (**Terminál** > **Nový terminál**)vytvorte virtuálne prostredie: `python -m venv .venv`
1. V termináli aktivujte virtuálne prostredie:
    1. Windows PowerShell – `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux – `source .venv/bin/activate`
1. Otvorte **pyproject.toml** a skontrolujte, či je závislosť pripnutá k súprave Python SDK 2.x používanej v tejto lekcii: `mcp` V termináli nainštalujte závislosti: `"mcp[cli]>=2.3.0,<3"`.
1. V zobrazení `pip install -e .[dev]`
1. Prieskumník **na** paneli Aktivita **rozbaľte adresár**, src **a vyberte súbor** server.py **aby ste ho otvorili v editore.** Nahraďte kód v súbore
1. server.py **nasledujúcim kódom a uložte ho:** Otvorte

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

1. src **init/\_\_py\_\_.V mcp 2.x sa**. a `host` odovzdávajú do `port` namiesto nastavenia v `server.run()` . Ak šablóna obsahuje `server.settings`a `server.settings.port = port` , odstráňte tieto dva riadky a zmeňte volanie `server.settings.host = "127.0.0.1"`v tej istej vetve, aby server používal prenos Streamable HTTP `server.run(...)` koncový bod (namiesto zastaraného prenosu SSE: `/mcp`) Otvorte

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. aitk **.mcp.json/Ak položka servera používa**. s adresou URL končiacou na `"type": "sse"` , zmeňte ju tak, aby sa Agent Builder pripájal ku koncovému bodu Streamable HTTP `/sse`ponechajte názov servera a port, ktoré vygenerovala šablóna (-4- Spustenie agenta s kalkulačkovým serverom MCP):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### Teraz, keď má váš agent k dispozícii nástroje, je čas ich použiť

V tejto časti budete zadávať agentovi výzvy a testovať a overovať, či agent používa vhodný nástroj z kalkulačkového servera MCP.! Snímka obrazovky agenta Calculator Agent, ktorý v nástroji Microsoft Foundry Toolkit vyvoláva kalkulačkové nástroje MCP.

![Kalkulačkový server MCP spustíte na svojom lokálnom počítači. Nástroj](../../../../translated_images/sk/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Agent **Builder
hostí klienta MCP, ktorý sa k nemu pripája.** Stlačením klávesu

1. spustíte ladenie servera MCP. Nástroj `F5` Agent **Prompt (Builder) sa otvorí na novej karte editora. Stav servera je viditeľný v termináli.** Do poľa
1. Výzva používateľa **nástroja** Agent **Prompt (Builder) zadajte nasledujúcu výzvu:**, Kliknutím na tlačidlo `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Spustiť **vygenerujete odpoveď agenta.** Skontrolujte výstup agenta. Správny výsledok výpočtu je
1. Skontrolujte podrobnosti volania nástrojov. Model môže vybrať iné nástroje alebo odpovedať **$55**.
1. bez použitia nástroja. Postup pri použití nástroja môže vyzerať takto:
   Agent vyberie nástroje
    - násobiť **a** odčítať **.** Príslušné hodnoty
    - a `a` sa priradia nástroju `b` násobiť **.** Príslušné hodnoty
    - a `a` sa priradia nástroju `b` odčítať **.** Odpoveď každého nástroja sa zobrazí v príslušnom poli
    - Odpoveď nástroja **.**.
    - Konečný výstup modelu sa zobrazí v poli **Odpoveď modelu**.
1. Odošlite ďalšie výzvy a pokračujte v testovaní agenta. Existujúcu výzvu môžete upraviť v poli **Výzva používateľa** kliknutím do poľa a nahradením existujúcej výzvy.
1. Po dokončení testovania agenta môžete server zastaviť v **termináli** zadaním **CTRL/CMD+C** a ukončiť ho.

## Riešenie problémov

Ak sa inštalácia závislostí nepodarí, skontrolujte verziu Pythonu a výstup
terminálu a potom to skúste znova po aktivovaní virtuálneho prostredia. Ak sa agent
nedokáže pripojiť, skontrolujte vygenerovaný port a výstup terminálu servera.

## Úloha

Skúste do svojho súboru pridať ďalšiu položku nástroja **server.py** – napríklad: vrátiť druhú odmocninu čísla (. Odošlite ďalšie výzvy, pri ktorých by agent musel použiť nový nástroj)alebo existujúce nástroje (. Nezabudnite server reštartovať, aby sa načítali novo pridané nástroje.)Riešenie

## Riešenie

[Kľúčové poznatky](./solution/README.md)

## Z tejto kapitoly si treba zapamätať nasledujúce:

Microsoft Foundry Toolkit dokáže používať servery MCP a ich nástroje.

- Do serverov MCP môžete pridávať nové nástroje a rozširovať tak možnosti agenta podľa meniacich sa požiadaviek.
- Microsoft Foundry Toolkit obsahuje šablóny serverov MCP na vytváranie vlastných nástrojov.
- Overte si svoje vedomosti

## Čo treba urobiť po pridaní nástroja do spusteného servera? Reštartujte

server a potom skontrolujte, či hostiteľ zistil nový nástroj a dokáže ho vyvolať.
Ďalšie zdroje

## Dokumentácia k Microsoft Foundry Toolkit

- [Čo ďalej](https://aka.ms/AIToolkit/doc)

## Vráťte sa na

vzdelávaciu cestu [a pokračujte](../README.md#your-learning-path) .
kľúčové ponaučenia a fáza zabezpečenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->