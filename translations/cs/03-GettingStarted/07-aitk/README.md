# Používání serveru s Microsoft Foundry Toolkit for Visual Studio Code

Tato lekce se řídí specifikací [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník; nepovinné. **Odhadovaná doba:** 45–90 minut, bez započítání
nastavení. **Předpoklad:** [Váš první server](../01-first-server/README.md).

**Nepovinná cesta:** Přejděte od [svého prvního serveru](../01-first-server/README.md);
a poté se vraťte na [výukovou cestu](../README.md#your-learning-path).

Při vytváření agenta AI nejde jen o generování chytrých odpovědí; jde také o to, dát agentovi možnost jednat. Právě k tomu slouží Model Context Protocol (MCP) . MCP umožňuje agentům snadný a jednotný přístup k externím nástrojům a službám. Představte si to jako připojení agenta k sadě nástrojů, kterou může *skutečně* používat.
Jde pouze o přirovnání, nikoli o produkt Microsoft Foundry Toolbox; viz
[Toolkit, Toolbox a bridge](#toolkit-vs-toolbox-vs-bridge).

Představte si, že připojíte agenta k serveru MCP s kalkulačkou. Agent pak může provádět matematické operace pouhým zadáním výzvy, například „Kolik je 47 krát 89?“ – bez nutnosti natvrdo zakódovat logiku nebo vytvářet vlastní rozhraní API.

## Přehled

Tato lekce se věnuje připojení serveru MCP s kalkulačkou k agentovi pomocí nástroje
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
a umožní tak agentovi provádět matematické operace v přirozeném jazyce.

Microsoft Foundry Toolkit zjednodušuje vývoj a testování generativních
aplikací AI s místními modely i modely hostovanými v cloudu.

*Poznámka*: Toolkit v současné době podporuje šablony MCP pro Python a TypeScript.

## Toolkit, Toolbox a bridge

Tři podobné názvy označují různé věci
([glosáře](../../00-Introduction/glossary.md#foundry-toolkit)).

| Název | Co to je | Kdy to použít | Další informace |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Rozšíření pro VS Code používané v této lekci | Vyvíjíte agenty a servery MCP v editoru | [Přehled nástroje Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Spravovaný koncový bod MCP v projektu Foundry pro mnoho nástrojů: servery MCP, OpenAPI, A2A, vyhledávání na webu a další | Několik agentů potřebuje jeden spravovaný koncový bod; vyžaduje Azure (placené prostředky) | [Přehled nástroje Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Vzor používaný v kurzu: kód hostitele nabízí agentovi Foundry nástroje MCP jako funkční nástroje | Chcete, aby váš kód schvaloval a prováděl každé volání | [Lekce 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) a [volání funkcí](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit může vytvořit základní kód pro toolbox. Nástroj Toolbox označený jako
`require_approval=always` neblokuje `tools/call`, proto musí kód vašeho agenta
[nejprve požádat uživatele](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Poznámka k protokolu:** Kompatibilita nástroje Toolbox s MCP 2026-07-28 nebyla
> testována; tento kurz kompatibilitu nepotvrzuje. Sledujte ji v
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Cíle výuky

Na konci této lekce budete umět:

- Používat server MCP pomocí nástroje Microsoft Foundry Toolkit.
- Nakonfigurovat agenta tak, aby mohl zjišťovat a používat nástroje poskytované serverem MCP.
- Používat nástroje MCP prostřednictvím přirozeného jazyka.

## Postup

Zde je stručný přehled postupu:

- Vytvořte agenta a definujte jeho systémovou výzvu.
- Vytvořte server MCP s nástroji kalkulačky.
- Připojte Agent Builder k serveru MCP.
- Otestujte vyvolávání nástrojů agentem pomocí přirozeného jazyka.

Skvělé, teď když rozumíme postupu, nakonfigurujme agenta AI tak, aby prostřednictvím MCP využíval externí nástroje a rozšířil své schopnosti!

## Požadavky

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 a projekt Microsoft Foundry s nasazeným modelem.
  Používání modelu může být zpoplatněno.

## Cvičení: Použití serveru

V tomto cvičení vytvoříte, spustíte a vylepšíte agenta AI s nástroji ze
serveru MCP ve Visual Studio Code pomocí nástroje Microsoft Foundry Toolkit.

### -0- Přípravný krok: přidejte nasazení Microsoft Foundry GPT-5.1

Vytvořte prostředek Microsoft Foundry, nasaďte **GPT-5.1**, a přidejte nasazení
do **My Models**. Při výběru nasazení si prostudujte
[plán vyřazování modelů](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Otevřete **Microsoft Foundry Toolkit** na **panelu aktivit**.
1. V části **Catalog** vyberte **Models** a otevřete **Model Catalog**. Výběrem položky **Models** se otevře **Model Catalog** na nové kartě editoru.
1. Připojte svůj projekt Microsoft Foundry a vyberte nasazení **GPT-5.1** .
1. Kliknutím na **+ Add** přidejte nasazení do seznamu **My Models** .
1. Na **panelu aktivit**, ověřte, že se nasazení zobrazuje v seznamu.

### -1- Vytvoření agenta

Nástroj **Agent (Prompt) Builder** umožňuje vytvářet a přizpůsobovat vlastní agenty využívající AI. V této části vytvoříte nového agenta a přiřadíte mu model, který bude pohánět konverzaci.

1. Otevřete **Microsoft Foundry Toolkit** na **panelu aktivit**.
1. V části **Tools** vyberte **Agent (Prompt) Builder**. Výběrem položky **Agent (Prompt) Builder** se otevře **Agent (Prompt) Builder** na nové kartě editoru.
1. Klikněte na tlačítko **+ New Agent** . Rozšíření spustí průvodce nastavením prostřednictvím **palety příkazů**.
1. Zadejte název **Calculator Agent** a stiskněte **Enter**.
1. V nástroji **Agent (Prompt) Builder**, vyberte nasazení **GPT-5.1** Foundry.

### -2- Vytvoření systémové výzvy pro agenta

Po vytvoření základní podoby agenta je čas určit jeho osobnost a účel. V této části použijete funkci **Generate system prompt** k popisu zamýšleného chování agenta – v tomto případě kalkulačky – a necháte model, aby za vás vytvořil systémovou výzvu.

1. V části **Prompts** klikněte na tlačítko **Generate system prompt** . Tím se otevře tvůrce výzev, který pomocí AI vygeneruje systémovou výzvu pro agenta.
1. V okně **Generate a prompt** zadejte následující text: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Klikněte na tlačítko **Generate** . V pravém dolním rohu se zobrazí oznámení potvrzující, že se systémová výzva generuje. Po dokončení generování se výzva zobrazí v poli **System prompt** nástroje **Agent (Prompt) Builder**.
1. Zkontrolujte **System prompt** a případně ji upravte.

### -3- Vytvoření serveru MCP

Teď, když jste definovali systémovou výzvu agenta, která řídí jeho chování a odpovědi, je čas vybavit ho praktickými schopnostmi. V této části vytvoříte server MCP s kalkulačkou a nástroji pro sčítání, odčítání, násobení a dělení. Server umožní agentovi provádět matematické operace v reálném čase na základě výzev v přirozeném jazyce.

![Snímek obrazovky dolní části rozhraní Calculator Agent v Microsoft Foundry Toolkit for Visual Studio Code.](../../../../translated_images/cs/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit obsahuje šablony pro vytváření serverů MCP. Použijeme
šablonu Python pro server MCP s kalkulačkou.

Pro toto místní cvičení ponechte server navázaný na loopback. Do výzev neposílejte citlivé
údaje ani nesdílejte přihlašovací údaje; poskytovatel modelu výzvy obdrží.

*Poznámka*: Toolkit v současné době podporuje šablony MCP pro Python a TypeScript.

1. V části **Tools** nástroje **Agent (Prompt) Builder**, klikněte na tlačítko **+ MCP Server** . Rozšíření spustí průvodce nastavením prostřednictvím **palety příkazů**.
1. Vyberte **+ Add Server**.
1. Vyberte **Create a New MCP Server**.
1. Vyberte **python-weather** jako šablonu.
1. Vyberte **Default folder** pro uložení šablony serveru MCP.
1. Zadejte následující název serveru: **Calculator**
1. Otevře se nové okno Visual Studio Code. Vyberte **Yes, I trust the authors**.
1. V terminálu (**Terminal** > **New Terminal**)vytvořte virtuální prostředí: `python -m venv .venv`
1. V terminálu aktivujte virtuální prostředí:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Otevřete **pyproject.toml** a ověřte, že je závislost `mcp` připnutá k sadě Python SDK verze 2.x použité v této lekci: `"mcp[cli]>=2.3.0,<3"`.
1. V terminálu nainstalujte závislosti: `pip install -e .[dev]`
1. V zobrazení **Explorer** na **panelu aktivit**, rozbalte adresář **src** a výběrem souboru **server.py** jej otevřete v editoru.
1. Nahraďte kód v souboru **server.py** následujícím kódem a uložte ho:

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

1. Otevřete **src/\_\_init\_\_.py**. V mcp 2.x se `host` a `port` předávají do `server.run()` místo toho, aby se nastavovaly v `server.settings`. Pokud šablona obsahuje `server.settings.port = port` a `server.settings.host = "127.0.0.1"`, tyto dva řádky odstraňte a změňte volání `server.run(...)` ve stejné větvi tak, aby server používal přenos Streamable HTTP (koncový bod `/mcp`) místo zastaralého přenosu SSE:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Otevřete **.aitk/mcp.json**. Pokud položka serveru používá `"type": "sse"` s adresou URL končící na `/sse`, upravte ji tak, aby se Agent Builder připojoval ke koncovému bodu Streamable HTTP (název serveru a port vygenerované šablonou ponechte):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Spuštění agenta se serverem MCP s kalkulačkou

Teď, když má váš agent k dispozici nástroje, je čas je použít! V této části budete agentovi zadávat výzvy a ověřovat, zda používá vhodný nástroj ze serveru MCP s kalkulačkou.

![Snímek obrazovky agenta Calculator Agent, který vyvolává nástroje MCP kalkulačky v Microsoft Foundry Toolkit.](../../../../translated_images/cs/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Server MCP s kalkulačkou spustíte na místním počítači. Nástroj **Agent
Builder** hostuje klienta MCP, který se k němu připojí.

1. Stisknutím klávesy `F5` zahájíte ladění serveru MCP. Otevře se **Agent (Prompt) Builder** na nové kartě editoru. Stav serveru je viditelný v terminálu.
1. Do pole **User prompt** nástroje **Agent (Prompt) Builder**, zadejte následující výzvu: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Kliknutím na tlačítko **Run** vygenerujete odpověď agenta.
1. Zkontrolujte výstup agenta. Správný výsledek výpočtu je **$55**.
1. Zkontrolujte podrobnosti volání nástrojů. Model může zvolit jiné nástroje nebo odpovědět
   bez použití nástroje. Volání s použitím nástrojů může probíhat například takto:
    - Agent vybere nástroje **multiply** a **subtract** .
    - Příslušné hodnoty `a` a `b` se přiřadí nástroji **multiply** .
    - Příslušné hodnoty `a` a `b` se přiřadí nástroji **subtract** .
    - Odpověď každého nástroje se zobrazí v příslušné části **Tool Response**.
    - Konečný výstup modelu se zobrazí v závěrečné části **Model Response**.
1. Odesláním dalších výzev agenta dále otestujete. Stávající výzvu můžete upravit v poli **User prompt** kliknutím do pole a nahrazením jeho obsahu.
1. Po dokončení testování agenta můžete server zastavit v **terminálu** zadáním **CTRL/CMD+C** pro ukončení.

## Řešení potíží

Pokud instalace závislostí selže, zkontrolujte verzi Pythonu a výstup
terminálu a po aktivaci virtuálního prostředí instalaci zkuste znovu. Pokud se agent
nemůže připojit, zkontrolujte vygenerovaný port a výstup terminálu serveru.

## Zadání

Zkuste do serveru přidat další nástroj **server.py** v souboru (například pro vrácení druhé odmocniny čísla). Odešlete další výzvy, které by vyžadovaly, aby agent použil váš nový nástroj (nebo stávající nástroje). Nezapomeňte server restartovat, aby se načetly nově přidané nástroje.

## Řešení

[Řešení](./solution/README.md)

## Klíčová zjištění

Hlavní poznatky z této kapitoly jsou následující:

- Microsoft Foundry Toolkit dokáže používat servery MCP a jejich nástroje.
- Do serverů MCP můžete přidávat nové nástroje a rozšiřovat tak schopnosti agenta podle měnících se požadavků.
- Microsoft Foundry Toolkit obsahuje šablony serverů MCP pro vytváření vlastních nástrojů.

## Ověřte si znalosti

Co byste měli udělat po přidání nástroje do spuštěného serveru? Restartovat
server a pak ověřit, že hostitel nový nástroj objeví a vyvolá.

## Další zdroje

- [Dokumentace k Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Co dál

Vraťte se na [výukovou cestu](../README.md#your-learning-path) a pokračujte
základní lekce a fáze zabezpečení.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->