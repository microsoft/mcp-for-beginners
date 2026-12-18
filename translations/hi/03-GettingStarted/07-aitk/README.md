# Visual Studio Code के लिए Microsoft Foundry Toolkit के साथ सर्वर का उपयोग करना

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती; वैकल्पिक। **अनुमानित समय:** 45–90 मिनट, इसमें शामिल नहीं है
सेटअप। **पूर्वापेक्षा:** [आपका पहला सर्वर](../01-first-server/README.md).

**वैकल्पिक पथ:** से [आपका पहला सर्वर](../01-first-server/README.md);
फिर वापस लौटें [लर्निंग पथ पर](../README.md#your-learning-path).

जब आप AI एजेंट बना रहे हों, तो बात केवल समझदारी भरे जवाब तैयार करने की नहीं होती; अपने एजेंट को कार्रवाई करने की क्षमता देना भी ज़रूरी होता है। यहीं Model Context Protocol (MCP) काम आता है। MCP एजेंटों के लिए बाहरी टूल और सेवाओं तक एकसमान तरीके से पहुँचना आसान बनाता है। इसे अपने एजेंट को ऐसे टूलबॉक्स से जोड़ने जैसा समझें, जिसका वह *वास्तव में* उपयोग कर सके।
यह केवल एक उपमा है, Microsoft Foundry Toolbox उत्पाद नहीं; देखें
[Toolkit बनाम Toolbox बनाम bridge](#toolkit-vs-toolbox-vs-bridge).

मान लीजिए कि आप किसी एजेंट को अपने calculator MCP सर्वर से जोड़ते हैं। अचानक, आपका एजेंट केवल “47 गुणा 89 कितना होता है?” जैसा प्रॉम्प्ट मिलने पर गणितीय संक्रियाएँ कर सकता है—लॉजिक को हार्डकोड करने या कस्टम API बनाने की ज़रूरत नहीं।

## अवलोकन

इस पाठ में बताया गया है कि एजेंट को calculator MCP सर्वर से कैसे जोड़ा जाए, इसके लिए उपयोग करें
[Visual Studio Code के लिए Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
जिससे आपका एजेंट प्राकृतिक भाषा के ज़रिए गणितीय संक्रियाएँ कर सके।

Microsoft Foundry Toolkit स्थानीय और क्लाउड-होस्ट किए गए मॉडल के साथ जनरेटिव
AI अनुप्रयोगों के विकास और परीक्षण को सरल बनाता है।

*ध्यान दें*: Toolkit वर्तमान में Python और TypeScript MCP टेम्पलेट का समर्थन करता है।

## Toolkit बनाम Toolbox बनाम bridge

तीन मिलते-जुलते नामों के अर्थ अलग-अलग हैं
([शब्दावली](../../00-Introduction/glossary.md#foundry-toolkit)).

| नाम | यह क्या है | इसे कब उपयोग करें | और जानें |
| --- | --- | --- | --- |
| **Foundry Toolkit** | एक VS Code एक्सटेंशन, जिसका उपयोग इस पाठ में किया गया है | आप अपने एडिटर में एजेंट और MCP सर्वर विकसित करते हैं | [Toolkit का अवलोकन](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | कई टूल के लिए Foundry प्रोजेक्ट में एक प्रबंधित MCP endpoint: MCP सर्वर, OpenAPI, A2A, वेब सर्च और अन्य | कई एजेंटों को एक नियंत्रित endpoint चाहिए; Azure आवश्यक है (सशुल्क संसाधन) | [Toolbox का अवलोकन](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | पाठ का एक पैटर्न: आपका होस्ट कोड Foundry एजेंट को MCP टूल, function tools के रूप में उपलब्ध कराता है | आप चाहते हैं कि आपका कोड हर कॉल को स्वीकृत करे और चलाए | [पाठ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) और [function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit, toolbox के लिए शुरुआती कोड तैयार कर सकता है। Toolbox का ऐसा टूल जिस पर
`require_approval=always` ब्लॉक नहीं करता `tools/call`लिखा हो, इसलिए आपके एजेंट के कोड को
[पहले उपयोगकर्ता से पूछना चाहिए](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **प्रोटोकॉल संबंधी नोट:** MCP 2026-07-28 के साथ Toolbox की संगतता का
> परीक्षण नहीं किया गया है; यह पाठ संगतता का कोई दावा नहीं करता। इसकी स्थिति यहाँ देखें
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## सीखने के उद्देश्य

इस पाठ के अंत तक, आप यह कर सकेंगे:

- Microsoft Foundry Toolkit के साथ MCP सर्वर का उपयोग करना।
- MCP सर्वर द्वारा उपलब्ध कराए गए टूल खोजने और उपयोग करने के लिए एजेंट कॉन्फ़िगरेशन सेट करना।
- प्राकृतिक भाषा के ज़रिए MCP टूल का उपयोग करना।

## दृष्टिकोण

यहाँ बताया गया है कि हमें उच्च स्तर पर इसे कैसे करना है:

- एक एजेंट बनाएँ और उसका system prompt परिभाषित करें।
- कैलकुलेटर टूल वाला MCP सर्वर बनाएँ।
- Agent Builder को MCP सर्वर से जोड़ें।
- प्राकृतिक भाषा के ज़रिए एजेंट के टूल इनवोकेशन का परीक्षण करें।

बहुत बढ़िया, अब जबकि हम प्रक्रिया समझ गए हैं, तो आइए MCP के ज़रिए बाहरी टूल का उपयोग करने के लिए AI एजेंट को कॉन्फ़िगर करें और उसकी क्षमताएँ बढ़ाएँ!

## पूर्वापेक्षाएँ

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code के लिए Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 और मॉडल डिप्लॉयमेंट वाला Microsoft Foundry प्रोजेक्ट।
  मॉडल अनुरोधों पर शुल्क लग सकता है।

## अभ्यास: सर्वर का उपयोग करना

इस अभ्यास में, आप टूल वाले AI एजेंट का निर्माण, उसे चलाना और बेहतर बनाना सीखेंगे, जो प्राप्त होंगे
Visual Studio Code के अंदर मौजूद MCP सर्वर से, Microsoft Foundry Toolkit का उपयोग करके।

### -0- पहला चरण, Microsoft Foundry GPT-5.1 डिप्लॉयमेंट जोड़ें

Microsoft Foundry संसाधन बनाएँ, डिप्लॉय करें **GPT-5.1**, और डिप्लॉयमेंट जोड़ें
में **My Models**. डिप्लॉयमेंट चुनते समय
[मॉडल रिटायरमेंट शेड्यूल](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
देखें।

1. खोलें **Microsoft Foundry Toolkit** यहाँ से **Activity Bar**.
1. में **Catalog** अनुभाग में, चुनें **Models** खोलने के लिए **Model Catalog**. चुनने पर **Models** खुलता है **Model Catalog** एक नए एडिटर टैब में।
1. अपने Microsoft Foundry प्रोजेक्ट से कनेक्ट करें और अपना **GPT-5.1** डिप्लॉयमेंट चुनें।
1. क्लिक करें **+ Add** डिप्लॉयमेंट को अपनी **My Models** सूची में जोड़ने के लिए।
1. में **Activity Bar**, पुष्टि करें कि डिप्लॉयमेंट सूची में दिखाई देता है।

### -1- एजेंट बनाएँ

यह **Agent (Prompt) Builder** आपको अपने AI-संचालित एजेंट बनाने और अनुकूलित करने की सुविधा देता है। इस अनुभाग में, आप एक नया एजेंट बनाएँगे और बातचीत को संचालित करने के लिए उसे एक मॉडल असाइन करेंगे।

1. खोलें **Microsoft Foundry Toolkit** यहाँ से **Activity Bar**.
1. में **Tools** अनुभाग में, चुनें **Agent (Prompt) Builder**. चुनने पर **Agent (Prompt) Builder** खुलता है **Agent (Prompt) Builder** एक नए एडिटर टैब में।
1. क्लिक करें **+ New Agent** बटन पर। एक्सटेंशन, इसके ज़रिए एक सेटअप विज़ार्ड शुरू करेगा **Command Palette**.
1. नाम दर्ज करें **Calculator Agent** और दबाएँ **Enter**.
1. में **Agent (Prompt) Builder**, अपना चुनें **GPT-5.1** Foundry डिप्लॉयमेंट।

### -2- एजेंट के लिए system prompt बनाएँ

एजेंट का शुरुआती ढाँचा तैयार होने के बाद, अब उसका व्यक्तित्व और उद्देश्य तय करने का समय है। इस अनुभाग में, आप **Generate system prompt** सुविधा का उपयोग करके एजेंट के अपेक्षित व्यवहार का वर्णन करेंगे—इस मामले में, एक कैलकुलेटर एजेंट—और मॉडल से अपने लिए system prompt लिखवाएँगे।

1. के लिए **Prompts** अनुभाग में, क्लिक करें **Generate system prompt** बटन पर। यह बटन prompt builder खोलता है, जो एजेंट के लिए system prompt तैयार करने हेतु AI का उपयोग करता है।
1. में **Generate a prompt** विंडो में, यह दर्ज करें: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. क्लिक करें **Generate** बटन पर। नीचे-दाएँ कोने में एक सूचना दिखाई देगी, जो पुष्टि करेगी कि system prompt तैयार किया जा रहा है। prompt तैयार हो जाने के बाद, वह **System prompt** फ़ील्ड में दिखाई देगा, जो **Agent (Prompt) Builder**.
1. की समीक्षा करें **System prompt** और आवश्यकतानुसार उसमें बदलाव करें।

### -3- MCP सर्वर बनाएँ

अब जबकि आपने एजेंट के व्यवहार और जवाबों को निर्देशित करने वाला उसका system prompt परिभाषित कर दिया है, तो अब एजेंट को व्यावहारिक क्षमताओं से लैस करने का समय है। इस अनुभाग में, आप जोड़, घटाव, गुणा और भाग की गणनाएँ करने वाले टूल के साथ calculator MCP सर्वर बनाएँगे। यह सर्वर आपके एजेंट को प्राकृतिक भाषा के प्रॉम्प्ट के जवाब में तुरंत गणितीय संक्रियाएँ करने की सुविधा देगा।

![Visual Studio Code के लिए Microsoft Foundry Toolkit में Calculator Agent इंटरफ़ेस के निचले भाग का स्क्रीनशॉट।](../../../../translated_images/hi/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit में MCP सर्वर बनाने के टेम्पलेट शामिल हैं। हम
calculator MCP सर्वर के लिए Python टेम्पलेट का उपयोग करेंगे।

इस स्थानीय अभ्यास के लिए सर्वर को loopback से ही बाइंड रखें। संवेदनशील
डेटा प्रॉम्प्ट में न भेजें और न ही क्रेडेंशियल साझा करें; मॉडल प्रदाता को प्रॉम्प्ट प्राप्त होते हैं।

*ध्यान दें*: Toolkit वर्तमान में Python और TypeScript MCP टेम्पलेट का समर्थन करता है।

1. में **Tools** अनुभाग में **Agent (Prompt) Builder**, क्लिक करें **+ MCP Server** बटन पर। एक्सटेंशन, इसके ज़रिए एक सेटअप विज़ार्ड शुरू करेगा **Command Palette**.
1. चुनें **+ Add Server**.
1. चुनें **Create a New MCP Server**.
1. चुनें **python-weather** टेम्पलेट के रूप में।
1. चुनें **Default folder** MCP सर्वर टेम्पलेट सहेजने के लिए।
1. सर्वर के लिए यह नाम दर्ज करें: **Calculator**
1. एक नई Visual Studio Code विंडो खुलेगी। चुनें **Yes, I trust the authors**.
1. टर्मिनल का उपयोग करके (**Terminal** > **New Terminal**)बनाएँ, एक वर्चुअल एनवायरनमेंट: `python -m venv .venv`
1. टर्मिनल का उपयोग करके, वर्चुअल एनवायरनमेंट सक्रिय करें:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. खोलें **pyproject.toml** और सुनिश्चित करें कि `mcp` डिपेंडेंसी इस पाठ में उपयोग किए गए 2.x Python SDK पर पिन की गई है: `"mcp[cli]>=2.3.0,<3"`.
1. टर्मिनल का उपयोग करके, डिपेंडेंसी इंस्टॉल करें: `pip install -e .[dev]`
1. में **Explorer** दृश्य, **Activity Bar**, में **src** डायरेक्टरी का विस्तार करें और चुनें **server.py** फ़ाइल को एडिटर में खोलने के लिए।
1. इसमें मौजूद कोड बदलें **server.py** फ़ाइल में नीचे दिया गया कोड डालें और सहेजें:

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

1. खोलें **src/\_\_init\_\_.py**. mcp 2.x में, `host` और `port` को पास किए जाते हैं `server.run()` पर सेट करने के बजाय `server.settings`। अगर टेम्पलेट में `server.settings.port = port` और `server.settings.host = "127.0.0.1"`हों, तो उन दोनों पंक्तियों को हटाएँ और उसी शाखा में `server.run(...)` कॉल बदलें, ताकि सर्वर Streamable HTTP ट्रांसपोर्ट का उपयोग करे (endpoint `/mcp`) पुराने SSE ट्रांसपोर्ट के बजाय:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. खोलें **.aitk/mcp.json**. अगर सर्वर एंट्री में `"type": "sse"` है और URL का अंत `/sse`से होता है, तो उसे बदलें ताकि Agent Builder Streamable HTTP endpoint से कनेक्ट हो (टेम्पलेट द्वारा जनरेट किया गया सर्वर नाम और पोर्ट बनाए रखें):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- calculator MCP सर्वर के साथ एजेंट चलाएँ

अब जबकि आपके एजेंट के पास टूल हैं, तो उनका उपयोग करने का समय है! इस अनुभाग में, आप एजेंट को प्रॉम्प्ट भेजकर जाँचेंगे और पुष्टि करेंगे कि एजेंट calculator MCP सर्वर से सही टूल का उपयोग करता है या नहीं।

![Microsoft Foundry Toolkit में MCP calculator टूल इनवोक करते Calculator Agent का स्क्रीनशॉट।](../../../../translated_images/hi/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

आप calculator MCP सर्वर को अपनी स्थानीय मशीन पर चलाएँगे। **Agent
Builder** एक MCP क्लाइंट होस्ट करता है, जो उससे कनेक्ट होता है।

1. दबाएँ `F5` MCP सर्वर की डिबगिंग शुरू करने के लिए। **Agent (Prompt) Builder** एक नए एडिटर टैब में खुलेगा। सर्वर की स्थिति टर्मिनल में दिखाई देती है।
1. में **User prompt** फ़ील्ड में **Agent (Prompt) Builder**, यह प्रॉम्प्ट दर्ज करें: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. क्लिक करें **Run** एजेंट का जवाब तैयार करने के लिए बटन पर।
1. एजेंट के आउटपुट की समीक्षा करें। सही अंकगणितीय परिणाम है **$55**.
1. टूल-कॉल के विवरण देखें। मॉडल अलग-अलग टूल चुन सकता है या जवाब दे सकता है
   बिना किसी टूल का उपयोग किए। टूल-आधारित रन में ये चरण हो सकते हैं:
    - एजेंट चुनता है **multiply** और **subtract** टूल।
    - संबंधित `a` और `b` मान इनके लिए असाइन किए जाते हैं **multiply** टूल।
    - संबंधित `a` और `b` मान इनके लिए असाइन किए जाते हैं **subtract** टूल।
    - हर टूल का जवाब संबंधित **Tool Response**.
    - मॉडल का अंतिम आउटपुट अंतिम **Model Response**.
1. एजेंट की और जाँच करने के लिए अतिरिक्त प्रॉम्प्ट भेजें। आप मौजूदा प्रॉम्प्ट को **User prompt** फ़ील्ड में क्लिक करके और मौजूदा प्रॉम्प्ट बदलकर संशोधित कर सकते हैं।
1. एजेंट का परीक्षण पूरा होने पर, आप **टर्मिनल** में **CTRL/CMD+C** दर्ज करके सर्वर बंद कर सकते हैं।

## समस्या निवारण

अगर डिपेंडेंसी इंस्टॉल नहीं होती हैं, तो Python संस्करण और टर्मिनल
आउटपुट जाँचें, फिर वर्चुअल एनवायरनमेंट सक्रिय करने के बाद दोबारा प्रयास करें। अगर एजेंट
कनेक्ट नहीं कर पाता, तो जनरेट किया गया पोर्ट और सर्वर का टर्मिनल आउटपुट जाँचें।

## असाइनमेंट

अपने **server.py** फ़ाइल में एक अतिरिक्त टूल एंट्री जोड़ने का प्रयास करें (उदाहरण: किसी संख्या का वर्गमूल लौटाएँ)। ऐसे अतिरिक्त प्रॉम्प्ट सबमिट करें जिनके लिए एजेंट को आपके नए टूल (या मौजूदा टूल का उपयोग करना पड़े)। नए जोड़े गए टूल लोड करने के लिए सर्वर को फिर से शुरू करना न भूलें।

## समाधान

[समाधान](./solution/README.md)

## मुख्य बातें

इस अध्याय की मुख्य बातें ये हैं:

- Microsoft Foundry Toolkit MCP सर्वर और उनके टूल का उपयोग कर सकता है।
- बदलती ज़रूरतों को पूरा करने के लिए एजेंट की क्षमताएँ बढ़ाते हुए, आप MCP सर्वर में नए टूल जोड़ सकते हैं।
- Microsoft Foundry Toolkit में कस्टम टूल बनाने के लिए MCP सर्वर टेम्पलेट शामिल हैं।

## अपनी समझ जाँचें

चल रहे सर्वर में टूल जोड़ने के बाद आपको क्या करना चाहिए?
सर्वर को फिर से शुरू करें, फिर जाँचें कि होस्ट नए टूल को खोजता और इनवोक करता है।

## अतिरिक्त संसाधन

- [Microsoft Foundry Toolkit का दस्तावेज़ीकरण](https://aka.ms/AIToolkit/doc)

## आगे क्या

वापस जाएँ [लर्निंग पथ पर](../README.md#your-learning-path) आगे बढ़ने के लिए
मुख्य सीख और सुरक्षा चरण।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->