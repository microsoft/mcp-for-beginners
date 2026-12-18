# Paggamit ng server gamit ang Microsoft Foundry Toolkit para sa Visual Studio Code

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan; opsyonal. **Tinatayang oras:** 45–90 minuto, hindi kasama ang
pagse-set up. **Kinakailangan:** [Ang iyong unang server](../01-first-server/README.md).

**Opsyonal na landas:** Mula sa [iyong unang server](../01-first-server/README.md);
pagkatapos ay bumalik sa [landas ng pag-aaral](../README.md#your-learning-path).

Kapag gumagawa ka ng AI agent, hindi lang ito tungkol sa pagbuo ng matatalinong tugon; tungkol din ito sa pagbibigay sa agent mo ng kakayahang kumilos. Dito pumapasok ang Model Context Protocol (MCP) Ginagawang madali ng MCP para sa mga agent ang pare-parehong pag-access sa mga panlabas na tool at serbisyo. Isipin ito na parang pagsaksak ng agent mo sa isang toolbox na maaari nitong *talagang* gamitin.
Analohiya lamang ito, hindi ang produktong Microsoft Foundry Toolbox; tingnan ang
[Toolkit kumpara sa Toolbox kumpara sa bridge](#toolkit-vs-toolbox-vs-bridge).

Ipagpalagay na ikinonekta mo ang isang agent sa iyong calculator MCP server. Biglang makakagawa na ng mga operasyong matematikal ang agent mo sa pamamagitan lamang ng pagtanggap ng prompt gaya ng “Ano ang 47 na minultiplika sa 89?”—hindi na kailangang mag-hardcode ng lohika o gumawa ng mga custom na API.

## Pangkalahatang-ideya

Saklaw ng araling ito kung paano ikonekta ang isang calculator MCP server sa isang agent gamit ang
[Microsoft Foundry Toolkit para sa Visual Studio Code](https://aka.ms/AIToolkit),
upang makapagsagawa ang agent mo ng mga operasyong matematikal gamit ang natural na wika.

Pinapasimple ng Microsoft Foundry Toolkit ang pagbuo at pagsubok ng mga generative
AI application gamit ang mga lokal at naka-host sa cloud na modelo.

*Tandaan*: Kasalukuyang sinusuportahan ng Toolkit ang mga Python at TypeScript MCP template.

## Toolkit kumpara sa Toolbox kumpara sa bridge

Magkakaiba ang kahulugan ng tatlong magkahawig na pangalan
([talasalitaan](../../00-Introduction/glossary.md#foundry-toolkit)).

| Pangalan | Ano ito | Kailan ito gagamitin | Matuto pa |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Isang extension ng VS Code na ginagamit sa araling ito | Bumubuo ka ng mga agent at MCP server sa iyong editor | [Pangkalahatang-ideya ng Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Isang pinamamahalaang MCP endpoint sa isang Foundry project para sa maraming tool: mga MCP server, OpenAPI, A2A, paghahanap sa web, at iba pa | Kailangan ng ilang agent ng iisang pinamamahalaang endpoint; kailangan ang Azure (mga bayad na resource) | [Pangkalahatang-ideya ng Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Isang pattern ng kurso: inilalantad ng iyong host code ang mga MCP tool sa isang Foundry agent bilang mga function tool | Gusto mong aprubahan at patakbuhin ng iyong code ang bawat tawag | [Aralin 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) at [pagtawag ng function](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Maaaring bumuo ang Toolkit ng starter code para sa isang toolbox. Ang isang Toolbox tool na minarkahang
`require_approval=always` ay hindi humaharang `tools/call`, kaya kailangang
[magtanong muna sa user](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Paalala tungkol sa protocol:** Hindi pa
> nasusubukan ang pagiging tugma ng Toolbox sa MCP 2026-07-28; walang pahayag tungkol sa pagiging tugma ang kursong ito. Subaybayan ito sa
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Mga Layunin sa Pag-aaral

Sa pagtatapos ng araling ito, magagawa mong:

- Gumamit ng MCP server sa pamamagitan ng Microsoft Foundry Toolkit.
- Mag-configure ng agent configuration upang matuklasan at magamit nito ang mga tool na ibinibigay ng MCP server.
- Gumamit ng mga MCP tool sa pamamagitan ng natural na wika.

## Pamamaraan

Ganito ang pangkalahatang pamamaraan natin:

- Gumawa ng agent at tukuyin ang system prompt nito.
- Gumawa ng MCP server na may mga calculator tool.
- Ikonekta ang Agent Builder sa MCP server.
- Subukan ang pagtawag ng tool ng agent sa pamamagitan ng natural na wika.

Ayos, ngayong nauunawaan na natin ang daloy, i-configure natin ang isang AI agent upang magamit ang mga panlabas na tool sa pamamagitan ng MCP at mapahusay ang mga kakayahan nito!

## Mga Kinakailangan

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit para sa Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 at isang Microsoft Foundry project na may model deployment.
  Maaaring may singil ang mga kahilingan sa modelo.

## Ehersisyo: Paggamit ng server

Sa ehersisyong ito, bubuo, magpapatakbo, at magpapahusay ka ng AI agent gamit ang mga tool mula sa
isang MCP server sa loob ng Visual Studio Code gamit ang Microsoft Foundry Toolkit.

### -0- Paunang hakbang, magdagdag ng Microsoft Foundry GPT-5.1 deployment

Gumawa ng Microsoft Foundry resource, mag-deploy ng **GPT-5.1**, at idagdag ang deployment
sa **My Models**. Suriin ang
[iskedyul ng pagreretiro ng modelo](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
kapag pumipili ng deployment.

1. Buksan ang **Microsoft Foundry Toolkit** mula sa **Activity Bar**.
1. Sa seksyong **Catalog** piliin ang **Models** upang buksan ang **Model Catalog**. Kapag pinili ang **Models** bubukas ang **Model Catalog** sa bagong tab ng editor.
1. Ikonekta ang iyong Microsoft Foundry project at piliin ang iyong **GPT-5.1** deployment.
1. I-click ang **+ Add** upang idagdag ang deployment sa iyong **My Models** listahan.
1. Sa **Activity Bar**, kumpirmahing lumitaw ang deployment sa listahan.

### -1- Gumawa ng agent

Nagbibigay-daan sa iyo ang **Agent (Prompt) Builder** na gumawa at mag-customize ng sarili mong mga agent na pinapagana ng AI. Sa seksiyong ito, gagawa ka ng bagong agent at magtatalaga ng modelo para patakbuhin ang pag-uusap.

1. Buksan ang **Microsoft Foundry Toolkit** mula sa **Activity Bar**.
1. Sa seksyong **Tools** piliin ang **Agent (Prompt) Builder**. Kapag pinili ang **Agent (Prompt) Builder** bubukas ang **Agent (Prompt) Builder** sa bagong tab ng editor.
1. I-click ang button na **+ New Agent** Ilulunsad ng extension ang setup wizard sa pamamagitan ng **Command Palette**.
1. Ilagay ang pangalan **Calculator Agent** at pindutin ang **Enter**.
1. Sa **Agent (Prompt) Builder**, piliin ang iyong **GPT-5.1** Foundry deployment.

### -2- Gumawa ng system prompt para sa agent

Ngayong naihanda na ang agent, panahon nang tukuyin ang personalidad at layunin nito. Sa seksiyong ito, gagamitin mo ang feature na **Generate system prompt** upang ilarawan ang nilalayong gawi ng agent—sa kasong ito, isang calculator agent—at ipasusulat sa modelo ang system prompt para sa iyo.

1. Sa seksyong **Prompts** i-click ang button na **Generate system prompt** Binubuksan ng button na ito ang prompt builder na gumagamit ng AI upang bumuo ng system prompt para sa agent.
1. Sa window na **Generate a prompt** ilagay ang sumusunod: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. I-click ang button na **Generate** May lalabas na notification sa kanang sulok sa ibaba na nagkukumpirmang binubuo ang system prompt. Kapag tapos na ang pagbuo ng prompt, lalabas ito sa field na **System prompt** ng **Agent (Prompt) Builder**.
1. Suriin ang **System prompt** at baguhin ito kung kinakailangan.

### -3- Gumawa ng MCP server

Ngayong natukoy mo na ang system prompt ng agent—na gagabay sa gawi at mga tugon nito—panahon nang bigyan ito ng mga praktikal na kakayahan. Sa seksiyong ito, gagawa ka ng calculator MCP server na may mga tool para magsagawa ng pagdaragdag, pagbabawas, pagpaparami, at paghahati. Magbibigay-daan ang server na ito sa agent mo na magsagawa ng mga operasyong matematikal nang real time bilang tugon sa mga prompt sa natural na wika.

![Screenshot ng ibabang bahagi ng interface ng Calculator Agent sa Microsoft Foundry Toolkit para sa Visual Studio Code.](../../../../translated_images/tl/aitk-add-mcp-server.9742cfddfe808353.webp)

May mga template ang Microsoft Foundry Toolkit para gumawa ng mga MCP server. Gagamitin natin ang
Python template para sa calculator MCP server.

Panatilihing nakatali ang server sa loopback para sa lokal na ehersisyong ito. Huwag magpadala ng sensitibong
data sa mga prompt o magbahagi ng mga kredensyal; natatanggap ng provider ng modelo ang mga prompt.

*Tandaan*: Kasalukuyang sinusuportahan ng Toolkit ang mga Python at TypeScript MCP template.

1. Sa seksyong **Tools** ng **Agent (Prompt) Builder**, i-click ang button na **+ MCP Server** Ilulunsad ng extension ang setup wizard sa pamamagitan ng **Command Palette**.
1. Piliin ang **+ Add Server**.
1. Piliin ang **Create a New MCP Server**.
1. Piliin ang **python-weather** bilang template.
1. Piliin ang **Default folder** upang i-save ang template ng MCP server.
1. Ilagay ang sumusunod na pangalan para sa server: **Calculator**
1. Magbubukas ang bagong window ng Visual Studio Code. Piliin ang **Yes, I trust the authors**.
1. Gamit ang terminal (**Terminal** > **New Terminal**), gumawa ng virtual environment: `python -m venv .venv`
1. Gamit ang terminal, i-activate ang virtual environment:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Buksan ang **pyproject.toml** at tiyaking nakapirmi ang `mcp` dependency sa 2.x Python SDK na ginagamit sa araling ito: `"mcp[cli]>=2.3.0,<3"`.
1. Gamit ang terminal, i-install ang mga dependency: `pip install -e .[dev]`
1. Sa **Explorer** view ng **Activity Bar**, palawakin ang direktoryong **src** at piliin ang **server.py** upang buksan ang file sa editor.
1. Palitan ang code sa file na **server.py** ng sumusunod at i-save:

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

1. Buksan ang **src/\_\_init\_\_.py**. Sa mcp 2.x, `host` at `port` ay ipinapasa sa `server.run()` sa halip na itakda sa `server.settings`. Kung naglalaman ang template ng `server.settings.port = port` at `server.settings.host = "127.0.0.1"`, alisin ang dalawang linyang iyon at palitan ang `server.run(...)` tawag sa parehong sangay upang gamitin ng server ang Streamable HTTP transport (endpoint `/mcp`) sa halip na ang hindi na ginagamit na SSE transport:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Buksan ang **.aitk/mcp.json**. Kung gumagamit ang entry ng server ng `"type": "sse"` na may URL na nagtatapos sa `/sse`, baguhin ito upang kumonekta ang Agent Builder sa Streamable HTTP endpoint (panatilihin ang pangalan ng server at port na ginawa ng template):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Patakbuhin ang agent gamit ang calculator MCP server

Ngayong may mga tool na ang agent mo, panahon nang gamitin ang mga ito! Sa seksiyong ito, magpapadala ka ng mga prompt sa agent upang subukan at tiyakin kung ginagamit nito ang angkop na tool mula sa calculator MCP server.

![Screenshot ng Calculator Agent na gumagamit ng mga MCP calculator tool sa Microsoft Foundry Toolkit.](../../../../translated_images/tl/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Patatakbuhin mo ang calculator MCP server sa iyong lokal na makina. Ang **Agent
Builder** ay nagho-host ng MCP client na kumokonekta rito.

1. Pindutin ang `F5` upang simulan ang pag-debug ng MCP server. Bubukas ang **Agent (Prompt) Builder** sa bagong tab ng editor. Makikita ang katayuan ng server sa terminal.
1. Sa field na **User prompt** ng **Agent (Prompt) Builder**, ilagay ang sumusunod na prompt: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. I-click ang button na **Run** upang buuin ang tugon ng agent.
1. Suriin ang output ng agent. Ang tamang resulta ng aritmetika ay **$55**.
1. Suriin ang mga detalye ng pagtawag sa tool. Maaaring pumili ang modelo ng ibang mga tool o sumagot
   nang hindi gumagamit ng tool. Maaaring ganito ang mga hakbang sa isang pagpapatakbong gumagamit ng tool:
    - Pipiliin ng agent ang mga tool na **multiply** at **subtract** .
    - Itatalaga ang mga kaukulang `a` at `b` halaga para sa tool na **multiply** .
    - Itatalaga ang mga kaukulang `a` at `b` halaga para sa tool na **subtract** .
    - Ibibigay ang tugon mula sa bawat tool sa kaukulang **Tool Response**.
    - Ibibigay ang huling output mula sa modelo sa huling **Model Response**.
1. Magsumite ng mga karagdagang prompt upang mas masubukan ang agent. Maaari mong baguhin ang kasalukuyang prompt sa field na **User prompt** sa pamamagitan ng pag-click sa field at pagpapalit sa kasalukuyang prompt.
1. Kapag tapos ka nang subukan ang agent, maaari mong ihinto ang server sa pamamagitan ng **terminal** sa paglalagay ng **CTRL/CMD+C** upang ihinto ito.

## Pag-troubleshoot

Kung mabigo ang pag-install ng mga dependency, tingnan ang bersyon ng Python at ang output sa
terminal, pagkatapos ay subukan muli kapag na-activate na ang virtual environment. Kung hindi
makakonekta ang agent, tingnan ang nabuong port at output sa terminal ng server.

## Takdang-Aralin

Subukang magdagdag ng isa pang tool entry sa iyong file na **server.py** halimbawa: ibalik ang square root ng isang numero ((). Magsumite ng mga karagdagang prompt na mangangailangan sa agent na gamitin ang bago mong tool (o mga dati nang tool). Tiyaking i-restart ang server upang mai-load ang mga bagong idinagdag na tool.

## Solusyon

[Solusyon](./solution/README.md)

## Mahahalagang Punto

Narito ang mga pangunahing puntong natutuhan sa kabanatang ito:

- Maaaring gumamit ang Microsoft Foundry Toolkit ng mga MCP server at ng mga tool ng mga ito.
- Maaari kang magdagdag ng mga bagong tool sa mga MCP server upang palawakin ang mga kakayahan ng agent at matugunan ang nagbabagong mga pangangailangan.
- May mga template ang Microsoft Foundry Toolkit para sa paggawa ng mga MCP server na may mga custom na tool.

## Subukan ang iyong pagkaunawa

Pagkatapos magdagdag ng tool sa tumatakbong server, ano ang dapat mong gawin? I-restart ang
server, pagkatapos ay tiyaking natutuklasan at natatawag ng host ang bagong tool.

## Mga Karagdagang Mapagkukunan

- [Dokumentasyon ng Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Ano ang Susunod

Bumalik sa [landas ng pag-aaral](../README.md#your-learning-path) upang magpatuloy sa
mga pangunahing aral at yugto ng seguridad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->