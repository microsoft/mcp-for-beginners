# Använda en server med Microsoft Foundry Toolkit för Visual Studio Code

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare; valfritt. **Beräknad tidsåtgång:** 45–90 minuter, exklusive
konfiguration. **Förkunskaper:** [Din första server](../01-first-server/README.md).

**Valfri väg:** Börja med [din första server](../01-first-server/README.md);
och återgå sedan till [lärvägen](../README.md#your-learning-path).

När du bygger en AI-agent handlar det inte bara om att generera smarta svar, utan också om att ge agenten möjlighet att agera. Det är här Model Context Protocol (MCP) kommer in. MCP gör det enkelt för agenter att få åtkomst till externa verktyg och tjänster på ett enhetligt sätt. Tänk på det som att koppla in agenten i en verktygslåda som den kan *faktiskt* använda.
Det är bara en liknelse, inte produkten Microsoft Foundry Toolbox; se
[Toolkit jämfört med Toolbox och brygga](#toolkit-vs-toolbox-vs-bridge).

Anta att du ansluter en agent till din kalkylator-MCP-server. Plötsligt kan agenten utföra matematiska beräkningar bara genom att få en fråga som ”Vad är 47 gånger 89?” – utan att du behöver hårdkoda logik eller skapa anpassade API:er.

## Översikt

Den här lektionen visar hur du ansluter en kalkylator-MCP-server till en agent med
[Microsoft Foundry Toolkit för Visual Studio Code](https://aka.ms/AIToolkit),
så att agenten kan utföra matematiska beräkningar med naturligt språk.

Microsoft Foundry Toolkit effektiviserar utveckling och testning av generativa
AI-program med lokala modeller och modeller som finns i molnet.

*Obs*: Toolkit stöder för närvarande MCP-mallar för Python och TypeScript.

## Toolkit jämfört med Toolbox och brygga

Tre liknande namn med olika betydelser
([ordlista](../../00-Introduction/glossary.md#foundry-toolkit)).

| Namn | Vad det är | Använd det när | Läs mer |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Ett VS Code-tillägg som används i den här lektionen | Du utvecklar agenter och MCP-servrar i redigeraren | [Översikt över Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | En hanterad MCP-slutpunkt i ett Foundry-projekt för många verktyg: MCP-servrar, OpenAPI, A2A, webbsökning med mera | Flera agenter behöver en gemensam, styrd slutpunkt; Azure krävs (betalda resurser) | [Översikt över Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP-brygga** | Ett mönster i kursen: värdkoden erbjuder MCP-verktyg till en Foundry-agent som funktionsverktyg | Du vill att koden ska godkänna och köra varje anrop | [Lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) och [funktionsanrop](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit kan skapa startkod för en toolbox. Ett Toolbox-verktyg som är markerat
`require_approval=always` blockerar inte `tools/call`, så agentens kod måste
[fråga användaren först](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protokollanteckning:** Toolbox-kompatibilitet med MCP 2026-07-28 har inte
> testats; kursen gör inga påståenden om kompatibilitet. Följ utvecklingen i
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Lärandemål

När lektionen är slut ska du kunna:

- Använda en MCP-server med Microsoft Foundry Toolkit.
- Konfigurera en agent så att den kan identifiera och använda verktyg som tillhandahålls av MCP-servern.
- Använda MCP-verktyg med naturligt språk.

## Arbetsgång

Så här går vi till väga på en övergripande nivå:

- Skapa en agent och definiera dess systemprompt.
- Skapa en MCP-server med kalkylatorverktyg.
- Anslut Agent Builder till MCP-servern.
- Testa agentens verktygsanrop med naturligt språk.

Bra, nu när vi förstår arbetsflödet ska vi konfigurera en AI-agent så att den kan använda externa verktyg via MCP och därmed få utökade funktioner!

## Förkunskaper

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit för Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 och ett Microsoft Foundry-projekt med en modelldistribution.
  Modellanrop kan medföra kostnader.

## Övning: Använda en server

I den här övningen bygger, kör och förbättrar du en AI-agent med verktyg från
en MCP-server i Visual Studio Code med hjälp av Microsoft Foundry Toolkit.

### -0- Förberedelse: lägg till en Microsoft Foundry GPT-5.1-distribution

Skapa en Microsoft Foundry-resurs, distribuera **GPT-5.1**, och lägg till distributionen
i **Mina modeller**. Granska
[schemat för modellpensionering](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
när du väljer en distribution.

1. Öppna **Microsoft Foundry Toolkit** från **aktivitetsfältet**.
1. I avsnittet **Katalog** väljer du **Modeller** för att öppna **modellkatalogen**. Om du väljer **Modeller** öppnas **modellkatalogen** på en ny redigerarflik.
1. Anslut till Microsoft Foundry-projektet och välj din **GPT-5.1** distribution.
1. Klicka på **+ Lägg till** för att lägga till distributionen i listan **Mina modeller** .
1. I **aktivitetsfältet**, kontrollerar du att distributionen visas i listan.

### -1- Skapa en agent

Med **Agent (Prompt) Builder** kan du skapa och anpassa egna AI-drivna agenter. I det här avsnittet skapar du en ny agent och tilldelar den en modell som ska driva konversationen.

1. Öppna **Microsoft Foundry Toolkit** från **aktivitetsfältet**.
1. I avsnittet **Verktyg** väljer du **Agent (Prompt) Builder**. Om du väljer **Agent (Prompt) Builder** öppnas **Agent (Prompt) Builder** på en ny redigerarflik.
1. Klicka på knappen **+ Ny agent** . Tillägget startar en installationsguide via **kommandopaletten**.
1. Ange namnet **Calculator Agent** och tryck på **Enter**.
1. I **Agent (Prompt) Builder**, väljer du din **GPT-5.1** Foundry-distribution.

### -2- Skapa en systemprompt för agenten

När agentens grundstruktur har skapats är det dags att definiera dess personlighet och syfte. I det här avsnittet använder du funktionen **Generera systemprompt** för att beskriva agentens avsedda beteende – i det här fallet en kalkylatoragent – och låter modellen skriva systemprompten åt dig.

1. I avsnittet **Prompter** klickar du på knappen **Generera systemprompt** . Då öppnas promptverktyget, som använder AI för att generera en systemprompt för agenten.
1. I fönstret **Generera en prompt** anger du följande: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Klicka på knappen **Generera** . Ett meddelande visas i det nedre högra hörnet som bekräftar att systemprompten genereras. När genereringen är klar visas prompten i fältet **Systemprompt** i **Agent (Prompt) Builder**.
1. Granska **systemprompten** och ändra den vid behov.

### -3- Skapa en MCP-server

Nu när du har definierat agentens systemprompt, som styr dess beteende och svar, är det dags att utrusta agenten med praktiska funktioner. I det här avsnittet skapar du en kalkylator-MCP-server med verktyg för addition, subtraktion, multiplikation och division. Servern gör det möjligt för agenten att utföra matematiska beräkningar i realtid som svar på frågor på naturligt språk.

![Skärmbild av den nedre delen av gränssnittet för Calculator Agent i Microsoft Foundry Toolkit för Visual Studio Code.](../../../../translated_images/sv/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit innehåller mallar för att skapa MCP-servrar. Vi ska
använda Python-mallen för kalkylatorns MCP-server.

Låt servern vara bunden till loopback för den här lokala övningen. Skicka inte känsliga
data i prompter och dela inte autentiseringsuppgifter; modellprovidern tar emot prompterna.

*Obs*: Toolkit stöder för närvarande MCP-mallar för Python och TypeScript.

1. I avsnittet **Verktyg** i **Agent (Prompt) Builder**, klickar du på knappen **+ MCP Server** . Tillägget startar en installationsguide via **kommandopaletten**.
1. Välj **+ Lägg till server**.
1. Välj **Skapa en ny MCP-server**.
1. Välj **python-weather** som mall.
1. Välj **Standardmapp** för att spara MCP-servermallen.
1. Ange följande namn på servern: **Calculator**
1. Ett nytt Visual Studio Code-fönster öppnas. Välj **Ja, jag litar på utgivarna**.
1. Använd terminalen (**Terminal** > **Ny terminal**)för att skapa en virtuell miljö: `python -m venv .venv`
1. Använd terminalen för att aktivera den virtuella miljön:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Öppna **pyproject.toml** och kontrollera att `mcp` beroendet är låst till det Python SDK 2.x som används i den här lektionen: `"mcp[cli]>=2.3.0,<3"`.
1. Använd terminalen för att installera beroendena: `pip install -e .[dev]`
1. I vyn **Utforskaren** i **aktivitetsfältet**, expanderar du katalogen **src** och väljer **server.py** för att öppna filen i redigeraren.
1. Ersätt koden i filen **server.py** med följande och spara:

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

1. Öppna **src/\_\_init\_\_.py**. I mcp 2.x skickas `host` och `port` till `server.run()` i stället för att anges på `server.settings`. Om mallen innehåller `server.settings.port = port` och `server.settings.host = "127.0.0.1"`, tar du bort de två raderna och ändrar anropet till `server.run(...)` i samma gren så att servern använder Streamable HTTP-transportens (slutpunkt `/mcp`) i stället för den föråldrade SSE-transporten:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Öppna **.aitk/mcp.json**. Om serverposten använder `"type": "sse"` med en URL som slutar på `/sse`, ändrar du den så att Agent Builder ansluter till Streamable HTTP-slutpunkten (behåll servernamnet och porten som mallen genererade):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Kör agenten med kalkylatorns MCP-server

Nu när agenten har verktyg är det dags att använda dem! I det här avsnittet skickar du prompter till agenten för att testa och kontrollera om den använder rätt verktyg från kalkylatorns MCP-server.

![Skärmbild av Calculator Agent som anropar MCP-kalkylatorverktyg i Microsoft Foundry Toolkit.](../../../../translated_images/sv/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Du kör kalkylatorns MCP-server på din lokala dator. I **Agent
Builder** finns en MCP-klient som ansluter till den.

1. Tryck på `F5` för att starta felsökningen av MCP-servern. Fönstret **Agent (Prompt) Builder** öppnas på en ny redigerarflik. Serverns status visas i terminalen.
1. I fältet **Användarprompt** i **Agent (Prompt) Builder**, anger du följande prompt: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Klicka på knappen **Kör** för att generera agentens svar.
1. Granska agentens utdata. Det korrekta aritmetiska resultatet är **$55**.
1. Kontrollera informationen om verktygsanropen. Modellen kan välja andra verktyg eller svara
   utan att använda något verktyg. En verktygsbaserad körning kan se ut så här:
    - Agenten väljer verktygen **multiplicera** och **subtrahera** .
    - Motsvarande `a` och `b` värden tilldelas verktyget **multiplicera** .
    - Motsvarande `a` och `b` värden tilldelas verktyget **subtrahera** .
    - Svaret från varje verktyg visas i motsvarande **verktygssvar**.
    - Modellens slutliga utdata visas i det avslutande **modellsvar**.
1. Skicka fler prompter för att testa agenten ytterligare. Du kan ändra den befintliga prompten i fältet **Användarprompt** genom att klicka i fältet och ersätta den befintliga prompten.
1. När du är klar med att testa agenten kan du stoppa servern via **terminalen** genom att ange **CTRL/CMD+C** för att avsluta.

## Felsökning

Om installationen av beroenden misslyckas kontrollerar du Python-versionen och terminalens
utdata och försöker sedan igen efter att du aktiverat den virtuella miljön. Om agenten
inte kan ansluta kontrollerar du den genererade porten och serverns terminalutdata.

## Uppgift

Försök att lägga till ytterligare en verktygspost i filen **server.py** fil (t.ex. returnera kvadratroten ur ett tal). Skicka fler prompter som kräver att agenten använder det nya verktyget (eller befintliga verktyg). Kom ihåg att starta om servern så att de nya verktygen läses in.

## Lösning

[Lösning](./solution/README.md)

## Viktiga slutsatser

Det här är kapitlets viktigaste slutsatser:

- Microsoft Foundry Toolkit kan använda MCP-servrar och deras verktyg.
- Du kan lägga till nya verktyg i MCP-servrar och utöka agentens funktioner så att de uppfyller nya behov.
- Microsoft Foundry Toolkit innehåller MCP-servermallar för att skapa anpassade verktyg.

## Kontrollera dina kunskaper

Vad ska du göra när du har lagt till ett verktyg i en server som körs? Starta om
servern och kontrollera sedan att värden identifierar och anropar det nya verktyget.

## Ytterligare resurser

- [Dokumentation för Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Vad händer härnäst

Gå tillbaka till [lärvägen](../README.md#your-learning-path) för att fortsätta med
centrala lärdomar och säkerhetsfas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->