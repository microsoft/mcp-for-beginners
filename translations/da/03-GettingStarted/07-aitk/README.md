# Brug af en server med Microsoft Foundry Toolkit til Visual Studio Code

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder; valgfrit. **Anslået tid:** 45–90 minutter, eksklusive
opsætning. **Forudsætning:** [Din første server](../01-first-server/README.md).

**Valgfrit forløb:** Fra [din første server](../01-first-server/README.md);
og vend derefter tilbage til [læringsforløbet](../README.md#your-learning-path).

Når du bygger en AI-agent, handler det ikke kun om at generere intelligente svar; det handler også om at give agenten mulighed for at handle. Det er her, Model Context Protocol (MCP) kommer ind i billedet. MCP gør det nemt for agenter at få adgang til eksterne værktøjer og tjenester på en ensartet måde. Tænk på det som at tilslutte din agent til en værktøjskasse, den faktisk kan *bruge* .
Det er kun en analogi, ikke Microsoft Foundry Toolbox-produktet; se
[Toolkit kontra Toolbox kontra bridge](#toolkit-vs-toolbox-vs-bridge).

Lad os sige, at du forbinder en agent med din calculator-MCP-server. Pludselig kan agenten udføre matematiske operationer blot ved at modtage en prompt som »Hvad er 47 gange 89?« – uden behov for at hardcode logik eller bygge brugerdefinerede API'er.

## Oversigt

Denne lektion gennemgår, hvordan du forbinder en calculator-MCP-server med en agent ved hjælp af
[Microsoft Foundry Toolkit til Visual Studio Code](https://aka.ms/AIToolkit),
så agenten kan udføre matematiske operationer via naturligt sprog.

Microsoft Foundry Toolkit effektiviserer udvikling og test af generative
AI-programmer med lokalt hostede modeller og modeller, der hostes i skyen.

*Bemærk*: Toolkit understøtter i øjeblikket Python- og TypeScript-skabeloner til MCP.

## Toolkit kontra Toolbox kontra bridge

Tre lignende navne betyder forskellige ting
([ordliste](../../00-Introduction/glossary.md#foundry-toolkit)).

| Navn | Hvad det er | Brug det, når | Læs mere |
| --- | --- | --- | --- |
| **Foundry Toolkit** | En VS Code-udvidelse, der bruges i denne lektion | Du udvikler agenter og MCP-servere i din editor | [Oversigt over Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Et administreret MCP-endpoint i et Foundry-projekt til mange værktøjer: MCP-servere, OpenAPI, A2A, websøgning med mere | Flere agenter har brug for ét styret endpoint; kræver Azure (betalte ressourcer) | [Oversigt over Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Et mønster i kurset: din værtskode stiller MCP-værktøjer til rådighed for en Foundry-agent som funktionsværktøjer | Du vil have, at din kode godkender og udfører hvert kald | [Lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) og [funktionskald](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit kan oprette startkode til en toolbox. Et Toolbox-værktøj, der er markeret
`require_approval=always` blokerer ikke `tools/call`, så agentens kode skal
[spørge brugeren først](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protokolnote:** Toolbox-kompatibiliteten med MCP 2026-07-28 er ikke blevet
> testet; dette kursus fremsætter ingen påstand om kompatibilitet. Følg med i
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Læringsmål

Når denne lektion er gennemført, kan du:

- Bruge en MCP-server med Microsoft Foundry Toolkit.
- Konfigurere en agentkonfiguration, så den kan finde og bruge værktøjer fra MCP-serveren.
- Bruge MCP-værktøjer via naturligt sprog.

## Fremgangsmåde

Sådan skal vi gribe det an på et overordnet niveau:

- Oprette en agent og definere dens systemprompt.
- Oprette en MCP-server med calculator-værktøjer.
- Forbinde Agent Builder med MCP-serveren.
- Teste agentens værktøjskald via naturligt sprog.

Godt, nu hvor vi forstår forløbet, kan vi konfigurere en AI-agent til at bruge eksterne værktøjer via MCP og dermed udvide dens funktioner!

## Forudsætninger

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit til Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 og et Microsoft Foundry-projekt med en modelinstallation.
  Modelanmodninger kan medføre omkostninger.

## Øvelse: Brug af en server

I denne øvelse bygger, kører og udvider du en AI-agent med værktøjer fra
en MCP-server i Visual Studio Code ved hjælp af Microsoft Foundry Toolkit.

### -0- Forberedelse: Tilføj en Microsoft Foundry GPT-5.1-installation

Opret en Microsoft Foundry-ressource, installér **GPT-5.1**, og føj installationen til
på **Mine modeller**. Gennemgå
[tidsplanen for udfasning af modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
når du vælger en installation.

1. Åbn **Microsoft Foundry Toolkit** fra **Aktivitetslinjen**.
1. I afsnittet **Katalog** skal du vælge **Modeller** for at åbne **modelkataloget**. Når du vælger **Modeller** åbnes **modelkataloget** i en ny editorfane.
1. Opret forbindelse til dit Microsoft Foundry-projekt, og vælg din **GPT-5.1** installation.
1. Klik på **+ Tilføj** for at føje installationen til listen **Mine modeller** .
1. På **Aktivitetslinjen**, skal du bekræfte, at installationen vises på listen.

### -1- Opret en agent

Med **Agent (Prompt) Builder** kan du oprette og tilpasse dine egne AI-drevne agenter. I dette afsnit opretter du en ny agent og tildeler den en model, der skal drive samtalen.

1. Åbn **Microsoft Foundry Toolkit** fra **Aktivitetslinjen**.
1. I afsnittet **Værktøjer** skal du vælge **Agent (Prompt) Builder**. Når du vælger **Agent (Prompt) Builder** åbnes **Agent (Prompt) Builder** i en ny editorfane.
1. Klik på knappen **+ Ny agent** . Udvidelsen starter en konfigurationsguide via **Kommandopaletten**.
1. Indtast navnet **Calculator Agent** og tryk på **Enter**.
1. I **Agent (Prompt) Builder**, skal du vælge din **GPT-5.1** Foundry-installation.

### -2- Opret en systemprompt til agenten

Når agentens grundstruktur er oprettet, er det tid til at definere dens personlighed og formål. I dette afsnit bruger du funktionen **Generér systemprompt** til at beskrive agentens tilsigtede adfærd – i dette tilfælde en calculator-agent – og lader modellen skrive systemprompten for dig.

1. I afsnittet **Prompts** skal du klikke på knappen **Generér systemprompt** . Knappen åbner prompt builder, som bruger AI til at generere en systemprompt til agenten.
1. I vinduet **Generér en prompt** skal du indtaste følgende: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Klik på knappen **Generér** . Der vises en meddelelse i nederste højre hjørne, som bekræfter, at systemprompten genereres. Når genereringen er fuldført, vises prompten i feltet **Systemprompt** i **Agent (Prompt) Builder**.
1. Gennemgå **systemprompten** og redigér den om nødvendigt.

### -3- Opret en MCP-server

Nu hvor du har defineret agentens systemprompt, som styrer dens adfærd og svar, er det tid til at udstyre agenten med praktiske funktioner. I dette afsnit opretter du en calculator-MCP-server med værktøjer til at udføre addition, subtraktion, multiplikation og division. Serveren gør det muligt for agenten at udføre matematiske beregninger i realtid som svar på prompts i naturligt sprog.

![Skærmbillede af den nederste del af grænsefladen for Calculator Agent i Microsoft Foundry Toolkit til Visual Studio Code.](../../../../translated_images/da/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit indeholder skabeloner til oprettelse af MCP-servere. Vi
bruger Python-skabelonen til calculator-MCP-serveren.

Hold serveren bundet til loopback-adressen i denne lokale øvelse. Send ikke følsomme
data i prompts, og del ikke legitimationsoplysninger; modeludbyderen modtager promptsene.

*Bemærk*: Toolkit understøtter i øjeblikket Python- og TypeScript-skabeloner til MCP.

1. I afsnittet **Værktøjer** i **Agent (Prompt) Builder**, skal du klikke på knappen **+ MCP Server** . Udvidelsen starter en konfigurationsguide via **Kommandopaletten**.
1. Vælg **+ Tilføj server**.
1. Vælg **Opret en ny MCP-server**.
1. Vælg **python-weather** som skabelon.
1. Vælg **Standardmappe** for at gemme MCP-serverskabelonen.
1. Indtast følgende navn til serveren: **Calculator**
1. Et nyt Visual Studio Code-vindue åbnes. Vælg **Ja, jeg har tillid til forfatterne**.
1. Brug terminalen (**Terminal** > **Ny terminal**)til at oprette et virtuelt miljø: `python -m venv .venv`
1. Brug terminalen til at aktivere det virtuelle miljø:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Åbn **pyproject.toml** og sørg for, at `mcp` afhængigheden er fastlåst til det Python SDK 2.x, der bruges i denne lektion: `"mcp[cli]>=2.3.0,<3"`.
1. Brug terminalen til at installere afhængighederne: `pip install -e .[dev]`
1. I visningen **Stifinder** på **Aktivitetslinjen**, skal du udvide mappen **src** og vælge **server.py** for at åbne filen i editoren.
1. Erstat koden i filen **server.py** med følgende, og gem den:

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

1. Åbn **src/\_\_init\_\_.py**. I mcp 2.x videregives `host` og `port` til `server.run()` i stedet for at blive angivet på `server.settings`. Hvis skabelonen indeholder `server.settings.port = port` og `server.settings.host = "127.0.0.1"`, skal du fjerne de to linjer og ændre kaldet `server.run(...)` i den samme gren, så serveren bruger Streamable HTTP-transportens (endpoint `/mcp`) i stedet for den forældede SSE-transport:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Åbn **.aitk/mcp.json**. Hvis serverposten bruger `"type": "sse"` med en URL, der slutter på `/sse`, skal du ændre den, så Agent Builder opretter forbindelse til Streamable HTTP-endpointet (behold servernavnet og den port, som skabelonen genererede):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Kør agenten med calculator-MCP-serveren

Nu hvor agenten har værktøjer, er det tid til at bruge dem! I dette afsnit sender du prompts til agenten for at teste og validere, om den bruger det relevante værktøj fra calculator-MCP-serveren.

![Skærmbillede af Calculator Agent, der kalder MCP-calculator-værktøjer i Microsoft Foundry Toolkit.](../../../../translated_images/da/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Du kører calculator-MCP-serveren på din lokale maskine. Din **Agent
Builder** hoster en MCP-klient, der opretter forbindelse til den.

1. Tryk på `F5` for at starte fejlfinding af MCP-serveren. **Agent (Prompt) Builder** åbnes i en ny editorfane. Serverens status vises i terminalen.
1. I feltet **Brugerprompt** i **Agent (Prompt) Builder**, skal du indtaste følgende prompt: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Klik på knappen **Kør** for at generere agentens svar.
1. Gennemgå agentens output. Det korrekte resultat af beregningen er **$55**.
1. Kontrollér oplysningerne om værktøjskaldene. Modellen kan vælge andre værktøjer eller svare
   uden at bruge et værktøj. Et værktøjsbaseret forløb kan se sådan ud:
    - Agenten vælger værktøjerne **multiplikation** og **subtraktion** .
    - De tilhørende værdier `a` og `b` tildeles værktøjet **multiplikation** .
    - De tilhørende værdier `a` og `b` tildeles værktøjet **subtraktion** .
    - Svaret fra hvert værktøj vises i det tilsvarende **Værktøjssvar**.
    - Modellens endelige output vises i det endelige **modelsvar**.
1. Send flere prompts for at teste agenten yderligere. Du kan ændre den eksisterende prompt i feltet **Brugerprompt** ved at klikke i feltet og erstatte den eksisterende prompt.
1. Når du er færdig med at teste agenten, kan du stoppe serveren via **terminalen** ved at indtaste **CTRL/CMD+C** for at afslutte.

## Fejlfinding

Hvis installationen af afhængigheder mislykkes, skal du kontrollere Python-versionen og terminalens
output og derefter prøve igen, når du har aktiveret det virtuelle miljø. Hvis agenten
ikke kan oprette forbindelse, skal du kontrollere den genererede port og serverens terminaloutput.

## Opgave

Prøv at tilføje endnu en værktøjspost i filen **server.py** – for eksempel: returnér kvadratroden af et tal (f.eks.: returnér kvadratroden af et tal). Send flere prompts, der kræver, at agenten bruger dit nye værktøj (eller eksisterende værktøjer). Husk at genstarte serveren, så de nye værktøjer indlæses.

## Løsning

[Løsning](./solution/README.md)

## Vigtige pointer

Dette kapitel har følgende vigtige pointer:

- Microsoft Foundry Toolkit kan bruge MCP-servere og deres værktøjer.
- Du kan føje nye værktøjer til MCP-servere og dermed udvide agentens funktioner, så de opfylder skiftende behov.
- Microsoft Foundry Toolkit indeholder skabeloner til MCP-servere, så du kan oprette brugerdefinerede værktøjer.

## Test din forståelse

Hvad skal du gøre, når du har føjet et værktøj til en kørende server? Genstart
serveren, og kontrollér derefter, at værten finder og kalder det nye værktøj.

## Yderligere ressourcer

- [Dokumentation til Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Hvad nu?

Gå tilbage til [læringsforløbet](../README.md#your-learning-path) for at fortsætte
grundlæggende lektioner og sikkerhedsfase.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->