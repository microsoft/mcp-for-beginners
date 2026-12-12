# Visual Studio Code కోసం Microsoft Foundry Toolkit‌తో సర్వర్‌ను వినియోగించడం

ఈ పాఠం లక్ష్యంగా తీసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి; ఐచ్ఛికం. **అంచనా సమయం:** దీనికి అదనంగా 45–90 నిమిషాలు
సెటప్‌కు పట్టే సమయం. **ముందస్తు అవసరం:** [మీ మొదటి సర్వర్](../01-first-server/README.md).

**ఐచ్ఛిక మార్గం:** ముందుగా [మీ మొదటి సర్వర్‌కి వెళ్లి](../01-first-server/README.md);
ఆ తర్వాత తిరిగి రండి [అభ్యాస మార్గానికి](../README.md#your-learning-path).

మీరు AI ఏజెంట్‌ను రూపొందించేటప్పుడు, తెలివైన సమాధానాలను రూపొందించడమే కాదు; మీ ఏజెంట్ చర్యలు తీసుకునే సామర్థ్యాన్ని అందించడం కూడా ముఖ్యం. ఇక్కడే Model Context Protocol (MCP) ఉపయోగపడుతుంది. MCP ద్వారా ఏజెంట్లు బాహ్య సాధనాలు, సేవలను ఒకే విధమైన పద్ధతిలో సులభంగా యాక్సెస్ చేయగలవు. మీ ఏజెంట్‌ను ఉపయోగించగల సాధనాల పెట్టెకు అనుసంధానించినట్లు భావించండి—దాన్ని *నిజంగా* ఉపయోగించగలిగేలా.
ఇది కేవలం ఒక పోలిక మాత్రమే; Microsoft Foundry Toolbox ఉత్పత్తి కాదు. చూడండి
[Toolkit, Toolbox మరియు bridge మధ్య తేడా](#toolkit-vs-toolbox-vs-bridge).

మీరు ఒక ఏజెంట్‌ను calculator MCP సర్వర్‌కు అనుసంధానించారని అనుకుందాం. ఇప్పుడు “47ని 89తో గుణిస్తే ఎంత?” వంటి ప్రాంప్ట్ అందుకోవడం ద్వారానే మీ ఏజెంట్ గణిత కార్యకలాపాలను చేయగలదు—తర్కాన్ని కోడ్‌లో స్థిరపరచడం లేదా కస్టమ్ APIలను నిర్మించడం అవసరం లేదు.

## సారాంశం

ఈ పాఠంలో, calculator MCP సర్వర్‌ను ఏజెంట్‌కు ఎలా అనుసంధానించాలో నేర్చుకుంటారు
[Visual Studio Code కోసం Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
సహజ భాష ద్వారా మీ ఏజెంట్ గణిత కార్యకలాపాలు చేయగలిగేలా.

Microsoft Foundry Toolkit, జనరేటివ్
AI అప్లికేషన్‌లను స్థానికంగా మరియు క్లౌడ్‌లో హోస్ట్ చేసిన మోడళ్లతో అభివృద్ధి చేయడం, పరీక్షించడం సులభతరం చేస్తుంది.

*గమనిక*: ప్రస్తుతం Toolkit Python మరియు TypeScript MCP టెంప్లేట్‌లకు మద్దతు ఇస్తుంది.

## Toolkit, Toolbox మరియు bridge మధ్య తేడా

పేర్లు పోలి ఉన్నా, వాటి అర్థాలు వేర్వేరు
([పదకోశం](../../00-Introduction/glossary.md#foundry-toolkit)).

| పేరు | అది ఏమిటి | ఎప్పుడు ఉపయోగించాలి | మరింత తెలుసుకోండి |
| --- | --- | --- | --- |
| **Foundry Toolkit** | ఈ పాఠంలో ఉపయోగించే VS Code ఎక్స్‌టెన్షన్ | మీ ఎడిటర్‌లో ఏజెంట్లు, MCP సర్వర్‌లను అభివృద్ధి చేస్తారు | [Toolkit పరిచయం](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry ప్రాజెక్ట్‌లోని నిర్వహిత MCP ఎండ్‌పాయింట్; MCP సర్వర్‌లు, OpenAPI, A2A, వెబ్ శోధన వంటి అనేక సాధనాల కోసం | అనేక ఏజెంట్లకు ఒకే పాలనలోని ఎండ్‌పాయింట్ అవసరమైనప్పుడు; Azure అవసరం (చెల్లింపు వనరులు) | [Toolbox పరిచయం](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | కోర్సులోని ఒక నమూనా: మీ హోస్ట్ కోడ్, Foundry ఏజెంట్‌కు MCP సాధనాలను function tools‌గా అందిస్తుంది | ప్రతి కాల్‌కు మీ కోడ్ ఆమోదం తెలిపి అమలు చేయాలని మీరు కోరుకున్నప్పుడు | [పాఠం 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) మరియు [function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolbox కోసం ప్రారంభ కోడ్‌ను Toolkit రూపొందించగలదు. Toolbox సాధనానికి
`require_approval=always` నిరోధించదు `tools/call`అని గుర్తు పెట్టినట్లయితే, మీ ఏజెంట్ కోడ్ తప్పనిసరిగా
[ముందుగా వినియోగదారుని అడగాలి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **ప్రోటోకాల్ గమనిక:** MCP 2026-07-28తో Toolbox అనుకూలతను
> పరీక్షించలేదు; ఈ కోర్సు అనుకూలత గురించి ఎలాంటి హామీ ఇవ్వదు. దీన్ని ఇక్కడ అనుసరించండి
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## అభ్యాస లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- Microsoft Foundry Toolkit‌తో MCP సర్వర్‌ను వినియోగించడం.
- MCP సర్వర్ అందించే సాధనాలను కనుగొని ఉపయోగించేలా ఏజెంట్ కాన్ఫిగరేషన్‌ను సెటప్ చేయడం.
- సహజ భాష ద్వారా MCP సాధనాలను ఉపయోగించడం.

## విధానం

మొత్తంగా మనం దీన్ని ఇలా చేయాలి:

- ఒక ఏజెంట్‌ను సృష్టించి, దాని system prompt‌ను నిర్వచించండి.
- calculator సాధనాలతో MCP సర్వర్‌ను సృష్టించండి.
- Agent Builder‌ను MCP సర్వర్‌కు అనుసంధానించండి.
- సహజ భాష ద్వారా ఏజెంట్ సాధనాలను పిలవడాన్ని పరీక్షించండి.

సరే, ఇప్పుడు ఈ ప్రక్రియ అర్థమైంది కాబట్టి, MCP ద్వారా బాహ్య సాధనాలను ఉపయోగించేలా AI ఏజెంట్‌ను కాన్ఫిగర్ చేసి, దాని సామర్థ్యాలను పెంచుదాం!

## ముందస్తు అవసరాలు

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code కోసం Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 మరియు మోడల్ deployment ఉన్న Microsoft Foundry ప్రాజెక్ట్.
  మోడల్ అభ్యర్థనలకు ఛార్జీలు విధించబడవచ్చు.

## వ్యాయామం: సర్వర్‌ను వినియోగించడం

ఈ వ్యాయామంలో, మీరు సాధనాలతో కూడిన AI ఏజెంట్‌ను రూపొందించి, అమలు చేసి, మెరుగుపరుస్తారు
Visual Studio Codeలోని MCP సర్వర్ నుంచి; ఇందుకు Microsoft Foundry Toolkit‌ను ఉపయోగిస్తారు.

### -0- ముందస్తు దశ: Microsoft Foundry GPT-5.1 deployment‌ను జోడించండి

Microsoft Foundry వనరును సృష్టించి, **GPT-5.1**, ను deploy చేసి, ఆ deployment‌ను జోడించండి
కు **My Models**. deployment‌ను ఎంచుకునేటప్పుడు
[మోడల్ నిలిపివేత షెడ్యూల్‌ను](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
సమీక్షించండి.

1. తెరవండి **Microsoft Foundry Toolkit** ను **Activity Bar**.
1. లోని **Catalog** విభాగంలో, ఎంచుకోండి **Models** తెరవడానికి **Model Catalog**. ఎంచుకుంటే **Models** తెరుచుకుంటుంది **Model Catalog** కొత్త ఎడిటర్ ట్యాబ్‌లో.
1. మీ Microsoft Foundry ప్రాజెక్ట్‌కు కనెక్ట్ చేసి, మీ **GPT-5.1** deployment‌ను ఎంచుకోండి.
1. క్లిక్ చేయండి **+ Add** deployment‌ను మీ **My Models** జాబితాకు జోడించడానికి.
1. లోని **Activity Bar**, deployment జాబితాలో కనిపిస్తోందని నిర్ధారించండి.

### -1- ఏజెంట్‌ను సృష్టించండి

ఈ **Agent (Prompt) Builder** AI ఆధారిత మీ స్వంత ఏజెంట్‌లను సృష్టించి అనుకూలీకరించడానికి వీలు కల్పిస్తుంది. ఈ విభాగంలో, మీరు కొత్త ఏజెంట్‌ను సృష్టించి, సంభాషణకు శక్తినిచ్చే మోడల్‌ను కేటాయిస్తారు.

1. తెరవండి **Microsoft Foundry Toolkit** ను **Activity Bar**.
1. లోని **Tools** విభాగంలో, ఎంచుకోండి **Agent (Prompt) Builder**. ఎంచుకుంటే **Agent (Prompt) Builder** తెరుచుకుంటుంది **Agent (Prompt) Builder** కొత్త ఎడిటర్ ట్యాబ్‌లో.
1. క్లిక్ చేయండి **+ New Agent** బటన్‌ను. ఎక్స్‌టెన్షన్, **Command Palette**.
1. ద్వారా సెటప్ విజార్డ్‌ను ప్రారంభిస్తుంది. పేరును నమోదు చేయండి **Calculator Agent** అని, ఆపై నొక్కండి **Enter**.
1. లోని **Agent (Prompt) Builder**, మీ **GPT-5.1** Foundry deployment‌ను ఎంచుకోండి.

### -2- ఏజెంట్ కోసం system prompt‌ను సృష్టించండి

ఏజెంట్‌కు ప్రాథమిక నిర్మాణం సిద్ధమైన తర్వాత, దాని వ్యక్తిత్వం, ఉద్దేశాన్ని నిర్వచించాల్సిన సమయం వచ్చింది. ఈ విభాగంలో, మీరు **Generate system prompt** ఫీచర్‌ను ఉపయోగించి, ఏజెంట్ ఎలా ప్రవర్తించాలో—ఈ సందర్భంలో calculator agent‌గా—వివరిస్తారు; ఆపై మోడల్ మీ కోసం system prompt‌ను రాస్తుంది.

1. లోని **Prompts** విభాగంలో, క్లిక్ చేయండి **Generate system prompt** బటన్‌ను. ఈ బటన్, ఏజెంట్ కోసం system prompt‌ను రూపొందించడానికి AIని ఉపయోగించే prompt builder‌ను తెరుస్తుంది.
1. లోని **Generate a prompt** విండోలో, కింది వాటిని నమోదు చేయండి: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. క్లిక్ చేయండి **Generate** బటన్‌ను. దిగువ కుడి మూలలో system prompt రూపొందుతోందని తెలియజేసే నోటిఫికేషన్ కనిపిస్తుంది. prompt రూపొందడం పూర్తయిన తర్వాత, అది **System prompt** ఫీల్డ్‌లో కనిపిస్తుంది; ఇది **Agent (Prompt) Builder**.
1. సమీక్షించండి **System prompt** అవసరమైతే మార్చండి.

### -3- MCP సర్వర్‌ను సృష్టించండి

ఇప్పుడు మీరు ఏజెంట్ ప్రవర్తన, సమాధానాలకు మార్గనిర్దేశం చేసే system prompt‌ను నిర్వచించారు—దానికి ఆచరణాత్మక సామర్థ్యాలను అందించాల్సిన సమయం వచ్చింది. ఈ విభాగంలో, కూడిక, తీసివేత, గుణకారం, భాగహారం చేయడానికి సాధనాలతో కూడిన calculator MCP సర్వర్‌ను సృష్టిస్తారు. ఈ సర్వర్ సహజ భాషా ప్రాంప్ట్‌లకు ప్రతిస్పందనగా నిజ-సమయ గణిత కార్యకలాపాలను చేయడానికి మీ ఏజెంట్‌కు వీలు కల్పిస్తుంది.

![Visual Studio Code కోసం Microsoft Foundry Toolkit‌లోని Calculator Agent ఇంటర్‌ఫేస్ దిగువ భాగం స్క్రీన్‌షాట్.](../../../../translated_images/te/aitk-add-mcp-server.9742cfddfe808353.webp)

MCP సర్వర్‌లను సృష్టించేందుకు Microsoft Foundry Toolkit‌లో టెంప్లేట్‌లు ఉన్నాయి. మేము
calculator MCP సర్వర్ కోసం Python టెంప్లేట్‌ను ఉపయోగిస్తాము.

ఈ స్థానిక వ్యాయామం కోసం సర్వర్‌ను loopback‌కే పరిమితం చేయండి. సున్నితమైన
డేటాను ప్రాంప్ట్‌లలో పంపకండి లేదా ఆధారాలను పంచుకోకండి; మోడల్ ప్రొవైడర్‌కు ప్రాంప్ట్‌లు అందుతాయి.

*గమనిక*: ప్రస్తుతం Toolkit Python మరియు TypeScript MCP టెంప్లేట్‌లకు మద్దతు ఇస్తుంది.

1. లోని **Tools** విభాగంలో **Agent (Prompt) Builder**, క్లిక్ చేయండి **+ MCP Server** బటన్‌ను. ఎక్స్‌టెన్షన్, **Command Palette**.
1. ద్వారా సెటప్ విజార్డ్‌ను ప్రారంభిస్తుంది. ఎంచుకోండి **+ Add Server**.
1. ఎంచుకోండి **Create a New MCP Server**.
1. ఎంచుకోండి **python-weather** టెంప్లేట్‌గా.
1. ఎంచుకోండి **Default folder** MCP సర్వర్ టెంప్లేట్‌ను సేవ్ చేయడానికి.
1. సర్వర్‌కు కింది పేరును నమోదు చేయండి: **Calculator**
1. కొత్త Visual Studio Code విండో తెరుచుకుంటుంది. ఎంచుకోండి **Yes, I trust the authors**.
1. టెర్మినల్‌ను ఉపయోగించి (**Terminal** > **New Terminal**)తెరిచి, వర్చువల్ ఎన్విరాన్‌మెంట్‌ను సృష్టించండి: `python -m venv .venv`
1. టెర్మినల్‌ను ఉపయోగించి, వర్చువల్ ఎన్విరాన్‌మెంట్‌ను యాక్టివేట్ చేయండి:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. తెరవండి **pyproject.toml** ను, `mcp` ఈ పాఠంలో ఉపయోగించే 2.x Python SDKకే dependencyని స్థిరపరిచారని నిర్ధారించండి: `"mcp[cli]>=2.3.0,<3"`.
1. టెర్మినల్‌ను ఉపయోగించి, dependencies‌ను ఇన్‌స్టాల్ చేయండి: `pip install -e .[dev]`
1. లోని **Explorer** వీక్షణలో **Activity Bar**, ను విస్తరించి **src** డైరెక్టరీని, ఆపై ఎంచుకోండి **server.py** ఫైల్‌ను ఎడిటర్‌లో తెరవడానికి.
1. కోడ్‌ను దీనితో భర్తీ చేయండి **server.py** ఫైల్‌లో కింది కోడ్‌ను ఉంచి, సేవ్ చేయండి:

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

1. తెరవండి **src/\_\_init\_\_.py**. mcp 2.xలో, `host` మరియు `port` లకు పంపబడతాయి; `server.run()` పై సెట్ చేయడానికి బదులుగా `server.settings`. టెంప్లేట్‌లో `server.settings.port = port` మరియు `server.settings.host = "127.0.0.1"`ఉంటే, ఆ రెండు పంక్తులను తీసివేసి, `server.run(...)` కాల్‌ను అదే branch‌లో మార్చండి; అప్పుడు సర్వర్, Streamable HTTP transport‌ను ఉపయోగిస్తుంది (ఎండ్‌పాయింట్‌ను `/mcp`) పాతబడిన SSE transport‌కు బదులుగా:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. తెరవండి **.aitk/mcp.json**. సర్వర్ ఎంట్రీలో `"type": "sse"` తో ముగిసే URL ఉంటే `/sse`, Agent Builder Streamable HTTP endpoint‌కు కనెక్ట్ అయ్యేలా దాన్ని మార్చండి (టెంప్లేట్ రూపొందించిన సర్వర్ పేరు, port‌ను అలాగే ఉంచండి):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Calculator MCP సర్వర్‌తో ఏజెంట్‌ను అమలు చేయండి

ఇప్పుడు మీ ఏజెంట్‌కు సాధనాలు ఉన్నాయి; వాటిని ఉపయోగించే సమయం వచ్చింది! ఈ విభాగంలో, calculator MCP సర్వర్‌లోని తగిన సాధనాన్ని ఏజెంట్ ఉపయోగిస్తుందో లేదో పరీక్షించి నిర్ధారించడానికి దానికి ప్రాంప్ట్‌లు సమర్పిస్తారు.

![Microsoft Foundry Toolkit‌లో MCP calculator సాధనాలను ఉపయోగిస్తున్న Calculator Agent స్క్రీన్‌షాట్.](../../../../translated_images/te/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

calculator MCP సర్వర్‌ను మీ స్థానిక మెஷీన్‌లో అమలు చేస్తారు. దానికి కనెక్ట్ అయ్యే MCP క్లయింట్‌ను **Agent
Builder** హోస్ట్ చేస్తుంది.

1. నొక్కండి `F5` MCP సర్వర్‌ను డీబగ్ చేయడం ప్రారంభించడానికి. అప్పుడు **Agent (Prompt) Builder** కొత్త ఎడిటర్ ట్యాబ్‌లో తెరుచుకుంటుంది. సర్వర్ స్థితి టెర్మినల్‌లో కనిపిస్తుంది.
1. లోని **User prompt** ఫీల్డ్‌లో **Agent (Prompt) Builder**, కింది ప్రాంప్ట్‌ను నమోదు చేయండి: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. క్లిక్ చేయండి **Run** ఏజెంట్ సమాధానాన్ని రూపొందించడానికి బటన్‌ను.
1. ఏజెంట్ అవుట్‌పుట్‌ను సమీక్షించండి. సరైన గణిత ఫలితం **$55**.
1. సాధనం కాల్ వివరాలను పరిశీలించండి. మోడల్ వేర్వేరు సాధనాలను ఎంచుకోవచ్చు లేదా
   ఏ సాధనాన్నీ ఉపయోగించకుండా సమాధానం ఇవ్వవచ్చు. సాధనాలను ఉపయోగించే రన్ ఈ దశలను అనుసరించవచ్చు:
    - ఏజెంట్ ఎంచుకుంటుంది **multiply** మరియు **subtract** సాధనాలను.
    - సంబంధిత `a` మరియు `b` విలువలు **multiply** సాధనానికి కేటాయించబడతాయి.
    - సంబంధిత `a` మరియు `b` విలువలు **subtract** సాధనానికి కేటాయించబడతాయి.
    - ప్రతి సాధనం నుంచి వచ్చిన సమాధానం సంబంధిత **Tool Response**.
    - మోడల్ తుది అవుట్‌పుట్ చివరి **Model Response**.
1. ఏజెంట్‌ను మరింత పరీక్షించడానికి అదనపు ప్రాంప్ట్‌లను సమర్పించండి. ఇప్పటికే ఉన్న ప్రాంప్ట్‌ను మార్చాలంటే, **User prompt** ఫీల్డ్‌పై క్లిక్ చేసి, ఉన్న ప్రాంప్ట్‌ను కొత్తదానితో భర్తీ చేయండి.
1. ఏజెంట్‌ను పరీక్షించడం పూర్తయిన తర్వాత, **terminal** లో **CTRL/CMD+C** నమోదు చేసి సర్వర్‌ను ఆపవచ్చు.

## సమస్య పరిష్కారం

dependency ఇన్‌స్టాలేషన్ విఫలమైతే, Python వెర్షన్‌ను, టెర్మినల్
అవుట్‌పుట్‌ను తనిఖీ చేసి, వర్చువల్ ఎన్విరాన్‌మెంట్‌ను యాక్టివేట్ చేసిన తర్వాత మళ్లీ ప్రయత్నించండి. ఏజెంట్
కనెక్ట్ కాలేకపోతే, రూపొందించిన port‌ను, సర్వర్ టెర్మినల్ అవుట్‌పుట్‌ను తనిఖీ చేయండి.

## అసైన్‌మెంట్

మీ **server.py** ఫైల్‌కు (ఉదా: ఒక సంఖ్య వర్గమూలాన్ని అందించండి)కొత్త సాధనాన్ని ఉపయోగించాల్సిన లేదా (ఇప్పటికే ఉన్న సాధనాలను ఉపయోగించాల్సిన అదనపు ప్రాంప్ట్‌లను సమర్పించండి). కొత్తగా జోడించిన సాధనాలను లోడ్ చేయడానికి సర్వర్‌ను మళ్లీ ప్రారంభించండి.

## పరిష్కారం

[పరిష్కారం](./solution/README.md)

## ముఖ్యాంశాలు

ఈ అధ్యాయం నుంచి నేర్చుకున్న ముఖ్యాంశాలు:

- Microsoft Foundry Toolkit, MCP సర్వర్‌లను మరియు వాటి సాధనాలను వినియోగించగలదు.
- మారుతున్న అవసరాలకు అనుగుణంగా ఏజెంట్ సామర్థ్యాలను విస్తరించడానికి MCP సర్వర్‌లకు కొత్త సాధనాలను జోడించవచ్చు.
- కస్టమ్ సాధనాలను సృష్టించడానికి Microsoft Foundry Toolkit‌లో MCP సర్వర్ టెంప్లేట్‌లు ఉన్నాయి.

## మీ అవగాహనను పరీక్షించుకోండి

నడుస్తున్న సర్వర్‌కు సాధనాన్ని జోడించిన తర్వాత, మీరు ఏమి చేయాలి?
సర్వర్‌ను మళ్లీ ప్రారంభించి, హోస్ట్ కొత్త సాధనాన్ని కనుగొని పిలుస్తోందని తనిఖీ చేయాలి.

## అదనపు వనరులు

- [Microsoft Foundry Toolkit డాక్యుమెంటేషన్](https://aka.ms/AIToolkit/doc)

## తర్వాత ఏమిటి

తిరిగి వెళ్లండి [అభ్యాస మార్గానికి](../README.md#your-learning-path) కొనసాగించడానికి
ప్రధాన పాఠాలు మరియు భద్రతా దశ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->