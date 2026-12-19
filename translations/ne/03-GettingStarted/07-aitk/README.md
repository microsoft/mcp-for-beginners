# Visual Studio Code का लागि Microsoft Foundry Toolkit प्रयोग गरेर सर्भर उपभोग गर्ने

यो पाठमा लक्ष्य गरिएको छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** सुरुआती; वैकल्पिक। **अनुमानित समय:** 45–90 मिनेट,
सेटअप समयबाहेक। **पूर्वापेक्षा:** [तपाईंको पहिलो सर्भर](../01-first-server/README.md).

**वैकल्पिक मार्ग:** बाट [तपाईंको पहिलो सर्भर](../01-first-server/README.md);
त्यसपछि फर्कनुहोस् [सिकाइ मार्गमा](../README.md#your-learning-path).

AI एजेन्ट बनाउँदा, कुरा केवल बुद्धिमत्तापूर्ण जवाफहरू सिर्जना गर्ने मात्र होइन; तपाईंको एजेन्टलाई कार्य गर्न सक्ने क्षमता दिनु पनि हो। यहीँ Model Context Protocol (MCP) काम लाग्छ। MCP ले एजेन्टहरूलाई बाह्य उपकरण र सेवाहरूमा एकरूप तरिकाले पहुँच गर्न सजिलो बनाउँछ। यसलाई तपाईंको एजेन्टलाई उसले *वास्तवमै* प्रयोग गर्न सक्ने उपकरण बाकसमा जोडेजस्तै सम्झनुहोस्।
यो केवल एउटा उपमा हो, Microsoft Foundry Toolbox उत्पादन होइन; हेर्नुहोस्
[Toolkit, Toolbox र bridge बीचको भिन्नता](#toolkit-vs-toolbox-vs-bridge).

मानौँ तपाईंले कुनै एजेन्टलाई आफ्नो क्याल्कुलेटर MCP सर्भरसँग जोड्नुभयो। अब तपाईंको एजेन्टले “47 गुणा 89 कति हुन्छ?” जस्तो प्रम्प्ट पाएरै गणितीय हिसाब गर्न सक्छ—तर्कलाई कोडमा स्थिर पार्न वा आफूखुसी API बनाउन आवश्यक पर्दैन।

## सिंहावलोकन

यस पाठमा एजेन्टलाई क्याल्कुलेटर MCP सर्भरसँग कसरी जोड्ने भन्ने कुरा समेटिएको छ
[Visual Studio Code का लागि Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
जसले तपाईंको एजेन्टलाई प्राकृतिक भाषामार्फत गणितीय हिसाब गर्न सक्षम बनाउँछ।

Microsoft Foundry Toolkit ले स्थानीय र क्लाउडमा होस्ट गरिएका मोडेलहरू प्रयोग गरी जेनेरेटिभ
AI अनुप्रयोगहरूको विकास र परीक्षणलाई सरल बनाउँछ।

*नोट*: Toolkit ले हाल Python र TypeScript MCP टेम्प्लेटहरूलाई समर्थन गर्छ।

## Toolkit, Toolbox र bridge बीचको भिन्नता

मिल्दोजुल्दा तीन नामको अर्थ फरक-फरक हुन्छ
([शब्दावली](../../00-Introduction/glossary.md#foundry-toolkit)).

| नाम | यो के हो | कहिले प्रयोग गर्ने | थप जान्नुहोस् |
| --- | --- | --- | --- |
| **Foundry Toolkit** | VS Code एक्स्टेन्सन, यो पाठमा प्रयोग गरिएको | तपाईं आफ्नो एडिटरमा एजेन्ट र MCP सर्भरहरू विकास गर्नुहुन्छ | [Toolkit को सिंहावलोकन](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | धेरै उपकरणहरूका लागि Foundry परियोजनामा व्यवस्थापन गरिएको MCP endpoint: MCP सर्भर, OpenAPI, A2A, वेब खोज र अन्य | धेरै एजेन्टलाई एउटै नियन्त्रित endpoint चाहिन्छ; Azure आवश्यक हुन्छ (शुल्क लाग्ने स्रोतहरू) | [Toolbox को सिंहावलोकन](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | पाठ्यक्रमको एउटा ढाँचा: तपाईंको होस्ट कोडले Foundry एजेन्टलाई MCP उपकरणहरू function tools का रूपमा उपलब्ध गराउँछ | तपाईं आफ्नो कोडले प्रत्येक कल स्वीकृत र कार्यान्वयन गरोस् भन्ने चाहनुहुन्छ | [पाठ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) र [function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit ले toolbox का लागि प्रारम्भिक कोड तयार गर्न सक्छ।
`require_approval=always` रोक्दैन `tools/call`भनी चिन्ह लगाइएको Toolbox उपकरणले, त्यसैले तपाईंको एजेन्टको कोडले
[पहिले प्रयोगकर्तालाई सोध्नुपर्छ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **प्रोटोकलसम्बन्धी नोट:** MCP 2026-07-28 सँग Toolbox को अनुकूलता
> परीक्षण गरिएको छैन; यस पाठ्यक्रमले अनुकूलताको कुनै दाबी गर्दैन। यसको प्रगति यहाँ हेर्नुहोस्
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## सिकाइका उद्देश्यहरू

यो पाठको अन्त्यसम्ममा, तपाईं सक्षम हुनुहुनेछ:

- Microsoft Foundry Toolkit प्रयोग गरेर MCP सर्भर उपभोग गर्न।
- MCP सर्भरले उपलब्ध गराएका उपकरणहरू खोज्न र प्रयोग गर्न एजेन्ट कन्फिगरेसन मिलाउन।
- प्राकृतिक भाषामार्फत MCP उपकरणहरू प्रयोग गर्न।

## कार्यविधि

उच्च स्तरमा हामीले यसरी अघि बढ्नुपर्छ:

- एजेन्ट सिर्जना गर्नुहोस् र यसको system prompt परिभाषित गर्नुहोस्।
- क्याल्कुलेटर उपकरणहरू भएको MCP सर्भर सिर्जना गर्नुहोस्।
- Agent Builder लाई MCP सर्भरसँग जोड्नुहोस्।
- प्राकृतिक भाषामार्फत एजेन्टको उपकरण आह्वान परीक्षण गर्नुहोस्।

अब कार्यप्रवाह बुझेपछि, MCP मार्फत बाह्य उपकरणहरू प्रयोग गर्न AI एजेन्ट कन्फिगर गरौँ र यसको क्षमता बढाऔँ!

## पूर्वापेक्षाहरू

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code का लागि Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 र मोडेल डिप्लोयमेन्ट भएको Microsoft Foundry परियोजना।
  मोडेल अनुरोधहरूमा शुल्क लाग्न सक्छ।

## अभ्यास: सर्भर उपभोग गर्ने

यस अभ्यासमा, तपाईं उपकरणहरू भएको AI एजेन्ट बनाउनुहुनेछ, चलाउनुहुनेछ र सुधार गर्नुहुनेछ
Visual Studio Code भित्रको MCP सर्भरबाट Microsoft Foundry Toolkit प्रयोग गरेर।

### -०- पूर्वतयारी: Microsoft Foundry GPT-5.1 डिप्लोयमेन्ट थप्नुहोस्

Microsoft Foundry स्रोत सिर्जना गर्नुहोस्, **GPT-5.1**, डिप्लोय गर्नुहोस् र डिप्लोयमेन्ट थप्नुहोस्
मा **My Models**. डिप्लोयमेन्ट छान्दा
[मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
हेर्नुहोस्।

1. खोल्नुहोस् **Microsoft Foundry Toolkit** बाट **Activity Bar**.
1. मा **Catalog** खण्डमा, छान्नुहोस् **Models** खोल्न **Model Catalog**. छान्दा **Models** खुल्छ **Model Catalog** नयाँ एडिटर ट्याबमा।
1. आफ्नो Microsoft Foundry परियोजनामा जडान गर्नुहोस् र आफ्नो **GPT-5.1** डिप्लोयमेन्ट छान्नुहोस्।
1. क्लिक गर्नुहोस् **+ Add** डिप्लोयमेन्ट थप्न **My Models** सूचीमा।
1. मा **Activity Bar**, डिप्लोयमेन्ट सूचीमा देखिएको छ भनी पुष्टि गर्नुहोस्।

### -१- एजेन्ट सिर्जना गर्नुहोस्

Agent **एजेन्ट (Prompt) Builder** ले तपाईंलाई आफ्नै AI-सञ्चालित एजेन्टहरू सिर्जना र अनुकूलित गर्न सक्षम बनाउँछ। यस खण्डमा, तपाईं नयाँ एजेन्ट सिर्जना गर्नुहुनेछ र संवाद सञ्चालन गर्न एउटा मोडेल तोक्नुहुनेछ।

1. खोल्नुहोस् **Microsoft Foundry Toolkit** बाट **Activity Bar**.
1. को **Tools** खण्डमा, छान्नुहोस् **Agent (Prompt) Builder**. छान्दा **Agent (Prompt) Builder** खुल्छ **Agent (Prompt) Builder** नयाँ एडिटर ट्याबमा।
1. क्लिक गर्नुहोस् **+ New Agent** बटन। एक्स्टेन्सनले **Command Palette**.
1. नाम प्रविष्ट गर्नुहोस् **Calculator Agent** र थिच्नुहोस् **Enter**.
1. मा **Agent (Prompt) Builder**, आफ्नो छान्नुहोस् **GPT-5.1** Foundry डिप्लोयमेन्ट।

### -२- एजेन्टका लागि system prompt सिर्जना गर्नुहोस्

एजेन्टको आधार तयार भएपछि, यसको व्यक्तित्व र उद्देश्य परिभाषित गर्ने बेला भयो। यस खण्डमा, तपाईं **Generate system prompt** सुविधा प्रयोग गरेर एजेन्टको अपेक्षित व्यवहार वर्णन गर्नुहुनेछ—यस अवस्थामा, क्याल्कुलेटर एजेन्ट—र मोडेललाई तपाईंका लागि system prompt लेख्न लगाउनुहुनेछ।

1. का लागि **Prompts** खण्डमा, क्लिक गर्नुहोस् **Generate system prompt** बटन। यो बटनले एजेन्टका लागि system prompt तयार गर्न AI प्रयोग गर्ने prompt builder खोल्छ।
1. मा **Generate a prompt** विन्डोमा, तलको कुरा प्रविष्ट गर्नुहोस्: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. क्लिक गर्नुहोस् **Generate** बटन। तल-दायाँ कुनामा system prompt तयार भइरहेको छ भनी पुष्टि गर्ने सूचना देखिनेछ। prompt तयार भएपछि, त्यो **System prompt** क्षेत्रमा **Agent (Prompt) Builder**.
1. हेर्नुहोस् **System prompt** र आवश्यक भएमा परिमार्जन गर्नुहोस्।

### -३- MCP सर्भर सिर्जना गर्नुहोस्

अब तपाईंले एजेन्टको व्यवहार र जवाफलाई मार्गदर्शन गर्ने system prompt परिभाषित गरिसक्नुभयो, त्यसैले एजेन्टलाई व्यावहारिक क्षमता प्रदान गर्ने बेला भयो। यस खण्डमा, जोड, घटाउ, गुणन र भागका हिसाब गर्न सक्ने उपकरणहरू भएको क्याल्कुलेटर MCP सर्भर सिर्जना गर्नुहुनेछ। यस सर्भरले प्राकृतिक भाषाका प्रम्प्टहरूको जवाफमा एजेन्टलाई वास्तविक समयमा गणितीय हिसाब गर्न सक्षम बनाउनेछ।

![Visual Studio Code का लागि Microsoft Foundry Toolkit भित्रको Calculator Agent इन्टरफेसको तल्लो भागको स्क्रिनसट।](../../../../translated_images/ne/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit मा MCP सर्भरहरू सिर्जना गर्ने टेम्प्लेटहरू समावेश छन्। हामी
क्याल्कुलेटर MCP सर्भरका लागि Python टेम्प्लेट प्रयोग गर्नेछौँ।

यो स्थानीय अभ्यासका लागि सर्भरलाई loopback मा बाँधेर राख्नुहोस्। संवेदनशील
डाटा प्रम्प्टमा नपठाउनुहोस् वा प्रमाणहरू साझा नगर्नुहोस्; मोडेल प्रदायकले प्रम्प्टहरू प्राप्त गर्छ।

*नोट*: Toolkit ले हाल Python र TypeScript MCP टेम्प्लेटहरूलाई समर्थन गर्छ।

1. मा **Tools** खण्डको **Agent (Prompt) Builder**, क्लिक गर्नुहोस् **+ MCP Server** बटन। एक्स्टेन्सनले **Command Palette**.
1. छान्नुहोस् **+ Add Server**.
1. छान्नुहोस् **Create a New MCP Server**.
1. छान्नुहोस् **python-weather** टेम्प्लेटका रूपमा।
1. छान्नुहोस् **Default folder** MCP सर्भर टेम्प्लेट सुरक्षित गर्न।
1. सर्भरका लागि निम्न नाम प्रविष्ट गर्नुहोस्: **Calculator**
1. नयाँ Visual Studio Code विन्डो खुल्नेछ। छान्नुहोस् **Yes, I trust the authors**.
1. टर्मिनल प्रयोग गरेर (**Terminal** > **New Terminal**)खोल्नुहोस् र भर्चुअल वातावरण सिर्जना गर्नुहोस्: `python -m venv .venv`
1. टर्मिनल प्रयोग गरेर भर्चुअल वातावरण सक्रिय गर्नुहोस्:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. खोल्नुहोस् **pyproject.toml** र `mcp` यो पाठमा प्रयोग गरिएको 2.x Python SDK संस्करणमा निर्भरता निश्चित गरिएको छ भनी सुनिश्चित गर्नुहोस्: `"mcp[cli]>=2.3.0,<3"`.
1. टर्मिनल प्रयोग गरेर निर्भरताहरू स्थापना गर्नुहोस्: `pip install -e .[dev]`
1. को **Explorer** दृश्यमा **Activity Bar**, निर्देशिकालाई विस्तार गर्नुहोस् **src** र छान्नुहोस् **server.py** फाइललाई एडिटरमा खोल्न।
1. कोडलाई प्रतिस्थापन गर्नुहोस् **server.py** फाइलमा तलको कोड राखेर सुरक्षित गर्नुहोस्:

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

1. खोल्नुहोस् **src/\_\_init\_\_.py**. mcp 2.x मा, `host` र `port` लाई दिइन्छ `server.run()` मा सेट गर्नुको सट्टा `server.settings`। टेम्प्लेटमा `server.settings.port = port` र `server.settings.host = "127.0.0.1"`भए, ती दुई लाइन हटाउनुहोस् र `server.run(...)` सोही शाखामा रहेको कल परिवर्तन गर्नुहोस्, ताकि सर्भरले Streamable HTTP transport प्रयोग गरोस् (endpoint `/mcp`) अप्रचलित SSE transport को सट्टा:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. खोल्नुहोस् **.aitk/mcp.json**. यदि सर्भर प्रविष्टिमा `"type": "sse"` प्रयोग गरिएको URL को अन्त्यमा `/sse`छ भने, Agent Builder लाई Streamable HTTP endpoint मा जोडिने गरी परिवर्तन गर्नुहोस् (टेम्प्लेटले बनाएको सर्भरको नाम र पोर्ट यथावत् राख्नुहोस्):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -४- क्याल्कुलेटर MCP सर्भरसँग एजेन्ट चलाउनुहोस्

अब तपाईंको एजेन्टसँग उपकरणहरू छन्, त्यसैले तिनलाई प्रयोग गर्ने बेला भयो! यस खण्डमा, एजेन्टले क्याल्कुलेटर MCP सर्भरबाट उपयुक्त उपकरण प्रयोग गर्छ कि गर्दैन भनी परीक्षण र पुष्टि गर्न तपाईंले एजेन्टलाई प्रम्प्टहरू पठाउनुहुनेछ।

![Microsoft Foundry Toolkit मा Calculator Agent ले MCP क्याल्कुलेटर उपकरणहरू आह्वान गरेको स्क्रिनसट।](../../../../translated_images/ne/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

तपाईं स्थानीय कम्प्युटरमा क्याल्कुलेटर MCP सर्भर चलाउनुहुनेछ। **Agent
Builder** मा यससँग जोडिने MCP client होस्ट गरिएको हुन्छ।

1. थिच्नुहोस् `F5` MCP सर्भरको डिबगिङ सुरु गर्न। **Agent (Prompt) Builder** नयाँ एडिटर ट्याबमा खुल्नेछ। सर्भरको स्थिति टर्मिनलमा देखिन्छ।
1. को **User prompt** क्षेत्रमा **Agent (Prompt) Builder**, निम्न प्रम्प्ट प्रविष्ट गर्नुहोस्: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. क्लिक गर्नुहोस् **Run** बटन थिचेर एजेन्टको जवाफ तयार गर्नुहोस्।
1. एजेन्टको नतिजा हेर्नुहोस्। सही गणितीय नतिजा हो **$55**.
1. उपकरण-कलका विवरणहरू जाँच गर्नुहोस्। मोडेलले फरक उपकरणहरू रोज्न वा
   कुनै उपकरण प्रयोग नगरी जवाफ दिन सक्छ। उपकरण प्रयोग गरिएको कार्यमा यी चरणहरू हुन सक्छन्:
    - एजेन्टले **multiply** र **subtract** उपकरणहरू छान्छ।
    - सम्बन्धित `a` र `b` मानहरू **multiply** उपकरणका लागि तोकिन्छन्।
    - सम्बन्धित `a` र `b` मानहरू **subtract** उपकरणका लागि तोकिन्छन्।
    - प्रत्येक उपकरणबाट आएको जवाफ सम्बन्धित **Tool Response**.
    - मोडेलको अन्तिम नतिजा अन्तिम **Model Response**.
1. एजेन्टलाई थप परीक्षण गर्न थप प्रम्प्टहरू पठाउनुहोस्। तपाईं **User prompt** क्षेत्रमा क्लिक गरेर र रहेको प्रम्प्ट प्रतिस्थापन गरेर हालको प्रम्प्ट परिमार्जन गर्न सक्नुहुन्छ।
1. एजेन्टको परीक्षण सकिएपछि, तपाईं **टर्मिनल** मार्फत **CTRL/CMD+C** टाइप गरेर सर्भर बन्द गर्न सक्नुहुन्छ।

## समस्या निवारण

निर्भरता स्थापना असफल भएमा, Python संस्करण र टर्मिनलको
आउटपुट जाँच गर्नुहोस्, त्यसपछि भर्चुअल वातावरण सक्रिय गरेर फेरि प्रयास गर्नुहोस्। एजेन्टले
जडान गर्न नसकेमा, तयार गरिएको पोर्ट र सर्भरको टर्मिनल आउटपुट जाँच गर्नुहोस्।

## असाइनमेन्ट

तपाईंको **server.py** फाइलमा थप एउटा उपकरण प्रविष्टि थप्ने प्रयास गर्नुहोस् (उदाहरण: कुनै सङ्ख्याको वर्गमूल फर्काउने)एजेन्टलाई तपाईंको नयाँ उपकरण (वा पहिलेदेखिका उपकरणहरू)प्रयोग गर्नुपर्ने थप प्रम्प्टहरू पठाउनुहोस्। नयाँ थपिएका उपकरण लोड गर्न सर्भर पुनः सुरु गर्न नबिर्सनुहोस्।

## समाधान

[समाधान](./solution/README.md)

## मुख्य सिकाइहरू

यस अध्यायबाट सिकिएका मुख्य कुराहरू निम्न छन्:

- Microsoft Foundry Toolkit ले MCP सर्भरहरू र तिनका उपकरणहरू उपभोग गर्न सक्छ।
- बदलिँदो आवश्यकताअनुसार एजेन्टको क्षमता विस्तार गर्न MCP सर्भरमा नयाँ उपकरणहरू थप्न सक्नुहुन्छ।
- Microsoft Foundry Toolkit मा अनुकूलित उपकरणहरू सिर्जना गर्न MCP सर्भरका टेम्प्लेटहरू समावेश छन्।

## आफ्नो बुझाइ जाँच्नुहोस्

चलिरहेको सर्भरमा उपकरण थपेपछि तपाईंले के गर्नुपर्छ?
सर्भर पुनः सुरु गर्नुहोस्, त्यसपछि होस्टले नयाँ उपकरण पहिचान गरी आह्वान गरेको छ भनी जाँच्नुहोस्।

## थप स्रोतहरू

- [Microsoft Foundry Toolkit का दस्तावेज](https://aka.ms/AIToolkit/doc)

## अब के गर्ने

फर्कनुहोस् [सिकाइ मार्गमा](../README.md#your-learning-path) जारी राख्न
मुख्य सिकाइहरू र सुरक्षा चरण।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->