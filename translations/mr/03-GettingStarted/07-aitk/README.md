# Visual Studio Code साठी Microsoft Foundry Toolkit वापरून सर्व्हरचा वापर

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** नवशिक्या; ऐच्छिक. **नियोजनाचा अंदाज:** 45–90 मिनिटे, यामध्ये
सेटअपचा समावेश नाही. **पूर्वअट:** [तुमचा पहिला सर्व्हर](../01-first-server/README.md).

**ऐच्छिक मार्ग:** पासून [तुमचा पहिला सर्व्हर](../01-first-server/README.md);
आणि नंतर परत या [शिकण्याच्या मार्गावर](../README.md#your-learning-path).

AI एजंट तयार करताना केवळ हुशार प्रतिसाद तयार करणे महत्त्वाचे नसते; तुमच्या एजंटला कृती करण्याची क्षमता देणेही महत्त्वाचे असते. यासाठी Model Context Protocol (MCP) उपयोगी ठरते. MCP मुळे एजंटना बाह्य साधने आणि सेवांपर्यंत एकसमान पद्धतीने पोहोचणे सोपे होते. याची तुलना तुमच्या एजंटला अशा साधनांच्या पेटीशी जोडण्याशी करा, जी तो *प्रत्यक्षात* वापरू शकतो.
ही केवळ उपमा आहे, Microsoft Foundry Toolbox हे उत्पादन नाही; पाहा
[Toolkit विरुद्ध Toolbox विरुद्ध bridge](#toolkit-vs-toolbox-vs-bridge).

समजा, तुम्ही एजंटला तुमच्या calculator MCP server शी जोडता. अचानक, “47 गुणिले 89 किती?” अशा प्रॉम्प्टवरूनच तुमचा एजंट गणिती क्रिया करू शकतो—लॉजिक हार्डकोड करण्याची किंवा सानुकूल API तयार करण्याची गरज नाही.

## आढावा

या धड्यात एजंटला calculator MCP server शी कसे जोडायचे ते समाविष्ट आहे
[Visual Studio Code साठी Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
यामुळे तुमचा एजंट नैसर्गिक भाषेद्वारे गणिती क्रिया करू शकतो.

Microsoft Foundry Toolkit जनरेटिव्ह
AI अनुप्रयोगांचा स्थानिक आणि क्लाउडवर होस्ट केलेल्या मॉडेल्ससह विकास आणि चाचणी सुलभ करते.

*टीप*: Toolkit सध्या Python आणि TypeScript MCP टेम्पलेट्सना समर्थन देते.

## Toolkit विरुद्ध Toolbox विरुद्ध bridge

तीन सारख्या नावांचा अर्थ वेगवेगळा आहे
([शब्दकोश](../../00-Introduction/glossary.md#foundry-toolkit)).

| नाव | ते काय आहे | ते कधी वापरावे | अधिक जाणून घ्या |
| --- | --- | --- | --- |
| **Foundry Toolkit** | VS Code एक्स्टेंशन, या धड्यात वापरलेले | तुम्ही तुमच्या एडिटरमध्ये एजंट आणि MCP सर्व्हर विकसित करता | [Toolkit आढावा](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry प्रोजेक्टमधील व्यवस्थापित MCP endpoint; यात अनेक साधने असतात: MCP सर्व्हर, OpenAPI, A2A, वेब शोध आणि बरेच काही | अनेक एजंटना एका नियंत्रित endpoint ची गरज आहे; Azure आवश्यक आहे (सशुल्क संसाधने) | [Toolbox आढावा](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | अभ्यासक्रमातील पद्धत: तुमचा होस्ट कोड Foundry एजंटला function tools म्हणून MCP साधने उपलब्ध करून देतो | प्रत्येक कॉलला तुमच्या कोडने मंजुरी द्यावी आणि तो चालवावा असे तुम्हाला वाटते | [धडा 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) आणि [function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit toolbox साठी सुरुवातीचा कोड तयार करू शकते. Toolbox मधील साधनावर
`require_approval=always` ब्लॉक करत नाही `tools/call`अशी खूण असल्यास, तुमच्या एजंटच्या कोडने
[आधी वापरकर्त्याला विचारले पाहिजे](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **प्रोटोकॉलविषयक टीप:** MCP 2026-07-28 सह Toolbox ची सुसंगतता
> चाचणी केलेली नाही; हा अभ्यासक्रम सुसंगततेबाबत कोणताही दावा करत नाही. याचा मागोवा येथे ठेवा
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्ही हे करू शकाल:

- Microsoft Foundry Toolkit वापरून MCP सर्व्हरचा वापर करणे.
- MCP सर्व्हरने दिलेली साधने शोधून वापरण्यासाठी एजंट कॉन्फिगरेशन सेट करणे.
- नैसर्गिक भाषेद्वारे MCP साधने वापरणे.

## कार्यपद्धती

उच्च स्तरावर हे कसे करायचे ते पाहूया:

- एजंट तयार करा आणि त्याचा system prompt परिभाषित करा.
- कॅल्क्युलेटर साधनांसह MCP सर्व्हर तयार करा.
- Agent Builder ला MCP सर्व्हरशी जोडा.
- नैसर्गिक भाषेद्वारे एजंटची साधन-आवाहन प्रक्रिया तपासा.

छान, आता प्रक्रिया समजल्यावर, MCP द्वारे बाह्य साधनांचा वापर करण्यासाठी AI एजंट कॉन्फिगर करूया आणि त्याची क्षमता वाढवूया!

## पूर्वअटी

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code साठी Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 आणि मॉडेल डिप्लॉयमेंट असलेला Microsoft Foundry प्रोजेक्ट.
  मॉडेलच्या विनंत्यांमुळे शुल्क लागू शकते.

## सराव: सर्व्हरचा वापर

या सरावात, तुम्ही साधनांसह AI एजंट तयार कराल, चालवाल आणि अधिक सक्षम कराल
Visual Studio Code मधील MCP सर्व्हरचा Microsoft Foundry Toolkit वापरून.

### -0- पूर्वतयारी: Microsoft Foundry GPT-5.1 डिप्लॉयमेंट जोडा

Microsoft Foundry संसाधन तयार करा, **GPT-5.1**, डिप्लॉय करा आणि डिप्लॉयमेंट जोडा
मध्ये **My Models**. डिप्लॉयमेंट निवडताना
[मॉडेल निवृत्तीचे वेळापत्रक](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
पहा.

1. उघडा **Microsoft Foundry Toolkit** येथून **Activity Bar**.
1. मधील **Catalog** विभागात, निवडा **Models** उघडण्यासाठी **Model Catalog**. निवडल्यावर **Models** उघडते **Model Catalog** नव्या एडिटर टॅबमध्ये.
1. तुमचा Microsoft Foundry प्रोजेक्ट जोडा आणि तुमचे **GPT-5.1** डिप्लॉयमेंट निवडा.
1. क्लिक करा **+ Add** डिप्लॉयमेंट तुमच्या **My Models** यादीत जोडण्यासाठी.
1. मध्ये **Activity Bar**, डिप्लॉयमेंट यादीत दिसत असल्याची खात्री करा.

### -1- एजंट तयार करा

हा **Agent (Prompt) Builder** तुम्हाला स्वतःचे AI-आधारित एजंट तयार आणि सानुकूलित करू देतो. या विभागात, तुम्ही एक नवीन एजंट तयार कराल आणि संभाषणासाठी त्याला मॉडेल नेमून द्याल.

1. उघडा **Microsoft Foundry Toolkit** येथून **Activity Bar**.
1. मधील **Tools** विभागात, निवडा **Agent (Prompt) Builder**. निवडल्यावर **Agent (Prompt) Builder** उघडतो **Agent (Prompt) Builder** नव्या एडिटर टॅबमध्ये.
1. क्लिक करा **+ New Agent** बटण. एक्स्टेंशन **Command Palette**.
1. द्वारे सेटअप विझार्ड सुरू करेल. नाव प्रविष्ट करा **Calculator Agent** आणि दाबा **Enter**.
1. मध्ये **Agent (Prompt) Builder**, तुमचे निवडा **GPT-5.1** Foundry डिप्लॉयमेंट.

### -2- एजंटसाठी system prompt तयार करा

एजंटची मूलभूत रचना तयार झाली आहे; आता त्याचे व्यक्तिमत्त्व आणि उद्देश ठरवण्याची वेळ आहे. या विभागात, तुम्ही **Generate system prompt** वैशिष्ट्य वापरून एजंटचे अपेक्षित वर्तन वर्णन कराल—या प्रकरणात, कॅल्क्युलेटर एजंटचे—आणि मॉडेलला तुमच्यासाठी system prompt लिहू द्याल.

1. साठी **Prompts** विभागात, क्लिक करा **Generate system prompt** बटण. हे बटण prompt builder उघडते, जो एजंटसाठी system prompt तयार करण्यासाठी AI चा वापर करतो.
1. मध्ये **Generate a prompt** विंडोमध्ये, पुढील मजकूर प्रविष्ट करा: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. क्लिक करा **Generate** बटण. तळाच्या उजव्या कोपऱ्यात system prompt तयार होत असल्याची सूचना दिसेल. prompt तयार झाल्यावर, तो **System prompt** फील्डमध्ये **Agent (Prompt) Builder**.
1. तपासा **System prompt** आणि आवश्यक असल्यास त्यात बदल करा.

### -3- MCP सर्व्हर तयार करा

आता तुम्ही एजंटचा system prompt परिभाषित केला आहे—जो त्याच्या वर्तनाला आणि प्रतिसादांना दिशा देतो—त्याला व्यावहारिक क्षमता देण्याची वेळ आली आहे. या विभागात, बेरीज, वजाबाकी, गुणाकार आणि भागाकार करण्यासाठी साधनांसह calculator MCP server तयार कराल. हा सर्व्हर नैसर्गिक भाषेतील प्रॉम्प्टना प्रतिसाद म्हणून तुमच्या एजंटला रिअल-टाइम गणिती क्रिया करण्यास सक्षम करेल.

![Visual Studio Code साठी Microsoft Foundry Toolkit मधील Calculator Agent इंटरफेसच्या खालच्या भागाचा स्क्रीनशॉट.](../../../../translated_images/mr/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit मध्ये MCP सर्व्हर तयार करण्यासाठी टेम्पलेट्स समाविष्ट आहेत. आपण
कॅल्क्युलेटर MCP सर्व्हरसाठी Python टेम्पलेट वापरू.

या स्थानिक सरावासाठी सर्व्हरला loopback शी जोडलेले ठेवा. संवेदनशील
डेटा प्रॉम्प्टमध्ये पाठवू नका किंवा क्रेडेन्शियल्स शेअर करू नका; मॉडेल प्रदात्याला प्रॉम्प्ट मिळतात.

*टीप*: Toolkit सध्या Python आणि TypeScript MCP टेम्पलेट्सना समर्थन देते.

1. मध्ये **Tools** विभागातील **Agent (Prompt) Builder**, क्लिक करा **+ MCP Server** बटण. एक्स्टेंशन **Command Palette**.
1. द्वारे सेटअप विझार्ड सुरू करेल. निवडा **+ Add Server**.
1. निवडा **Create a New MCP Server**.
1. निवडा **python-weather** टेम्पलेट म्हणून.
1. निवडा **Default folder** MCP सर्व्हर टेम्पलेट जतन करण्यासाठी.
1. सर्व्हरसाठी पुढील नाव प्रविष्ट करा: **Calculator**
1. नवीन Visual Studio Code विंडो उघडेल. निवडा **Yes, I trust the authors**.
1. टर्मिनल वापरून (**Terminal** > **New Terminal**)तयार करा: `python -m venv .venv`
1. टर्मिनल वापरून, आभासी वातावरण सक्रिय करा:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. उघडा **pyproject.toml** आणि खात्री करा की `mcp` या धड्यात वापरलेल्या 2.x Python SDK आवृत्तीवर अवलंबित्व निश्चित केलेले आहे: `"mcp[cli]>=2.3.0,<3"`.
1. टर्मिनल वापरून, अवलंबित्वे स्थापित करा: `pip install -e .[dev]`
1. मधील **Explorer** दृश्यात **Activity Bar**, विस्तृत करा **src** डिरेक्टरी आणि निवडा **server.py** फाइल एडिटरमध्ये उघडण्यासाठी.
1. मधील कोडच्या जागी **server.py** फाइलमध्ये पुढील कोड लिहा आणि जतन करा:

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

1. उघडा **src/\_\_init\_\_.py**. mcp 2.x मध्ये, `host` आणि `port` यांना दिले जातात `server.run()` वर सेट करण्याऐवजी `server.settings`. टेम्पलेटमध्ये `server.settings.port = port` आणि `server.settings.host = "127.0.0.1"`असल्यास, त्या दोन ओळी काढून टाका आणि `server.run(...)` त्याच शाखेतील कॉल बदला, जेणेकरून सर्व्हर Streamable HTTP वाहतूक वापरेल (endpoint `/mcp`) नापसंत SSE वाहतुकीऐवजी:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. उघडा **.aitk/mcp.json**. सर्व्हर नोंदीत `"type": "sse"` अखेरीस असलेली URL वापरली असल्यास `/sse`, Agent Builder Streamable HTTP endpoint शी जोडला जाईल असे बदल करा (टेम्पलेटने तयार केलेले सर्व्हरचे नाव आणि पोर्ट तसेच ठेवा):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- calculator MCP server सह एजंट चालवा

आता तुमच्या एजंटकडे साधने आहेत; ती वापरण्याची वेळ आली आहे! या विभागात, calculator MCP server मधील योग्य साधन एजंट वापरतो का याची चाचणी आणि पडताळणी करण्यासाठी तुम्ही एजंटला प्रॉम्प्ट पाठवाल.

![Microsoft Foundry Toolkit मध्ये MCP कॅल्क्युलेटर साधने वापरणाऱ्या Calculator Agent चा स्क्रीनशॉट.](../../../../translated_images/mr/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

तुम्ही calculator MCP server तुमच्या स्थानिक मशीनवर चालवाल. **Agent
Builder** मध्ये त्याला जोडणारा MCP क्लायंट होस्ट केलेला आहे.

1. दाबा `F5` MCP सर्व्हरचे डीबगिंग सुरू करण्यासाठी. **Agent (Prompt) Builder** नव्या एडिटर टॅबमध्ये उघडेल. टर्मिनलमध्ये सर्व्हरची स्थिती दिसेल.
1. मधील **User prompt** फील्डमध्ये **Agent (Prompt) Builder**, पुढील प्रॉम्प्ट प्रविष्ट करा: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. क्लिक करा **Run** एजंटचा प्रतिसाद तयार करण्यासाठी बटण.
1. एजंटचा आउटपुट तपासा. योग्य अंकगणितीय उत्तर आहे **$55**.
1. साधन-कॉलचे तपशील तपासा. मॉडेल वेगळी साधने निवडू शकते किंवा उत्तर देऊ शकते
   साधन न वापरता. साधन वापरणारी प्रक्रिया अशी असू शकते:
    - एजंट निवडतो **multiply** आणि **subtract** साधने.
    - अनुक्रमे `a` आणि `b` मूल्ये यांना दिली जातात **multiply** साधन.
    - अनुक्रमे `a` आणि `b` मूल्ये यांना दिली जातात **subtract** साधन.
    - प्रत्येक साधनाचा प्रतिसाद संबंधित **Tool Response**.
    - मध्ये दिला जातो. मॉडेलचा अंतिम आउटपुट अंतिम **Model Response**.
1. एजंटची आणखी चाचणी करण्यासाठी अतिरिक्त प्रॉम्प्ट पाठवा. मधील विद्यमान प्रॉम्प्टमध्ये बदल करू शकता **User prompt** फील्डमध्ये क्लिक करून आणि विद्यमान प्रॉम्प्टच्या जागी नवीन प्रॉम्प्ट लिहून.
1. एजंटची चाचणी पूर्ण झाल्यावर, तुम्ही सर्व्हर थांबवू शकता **टर्मिनल** मध्ये प्रविष्ट करून **CTRL/CMD+C** बाहेर पडण्यासाठी.

## समस्यानिवारण

अवलंबित्वे स्थापित करण्यात अडचण आल्यास, Python आवृत्ती आणि टर्मिनलमधील
आउटपुट तपासा, नंतर आभासी वातावरण सक्रिय करून पुन्हा प्रयत्न करा. एजंटला
जोडता येत नसल्यास, तयार झालेला पोर्ट आणि सर्व्हरचे टर्मिनल आउटपुट तपासा.

## असाइनमेंट

तुमच्या **server.py** फाइलमध्ये (अतिरिक्त साधन नोंद जोडण्याचा प्रयत्न करा). एजंटला तुमचे नवीन साधन (किंवा विद्यमान साधने)वापरण्यास भाग पाडणारे अतिरिक्त प्रॉम्प्ट पाठवा. नव्याने जोडलेली साधने लोड होण्यासाठी सर्व्हर पुन्हा सुरू करा.

## उपाय

[उपाय](./solution/README.md)

## मुख्य मुद्दे

या प्रकरणातील मुख्य मुद्दे पुढीलप्रमाणे आहेत:

- Microsoft Foundry Toolkit MCP सर्व्हर आणि त्यांची साधने वापरू शकते.
- बदलत्या गरजा पूर्ण करण्यासाठी एजंटच्या क्षमता वाढवत, तुम्ही MCP सर्व्हरमध्ये नवीन साधने जोडू शकता.
- सानुकूल साधने तयार करण्यासाठी Microsoft Foundry Toolkit मध्ये MCP सर्व्हर टेम्पलेट्स समाविष्ट आहेत.

## तुमची समज तपासा

चालू सर्व्हरमध्ये साधन जोडल्यानंतर तुम्ही काय करावे?
सर्व्हर पुन्हा सुरू करा, त्यानंतर होस्ट नवीन साधन शोधतो आणि वापरतो याची खात्री करा.

## अतिरिक्त संसाधने

- [Microsoft Foundry Toolkit दस्तऐवज](https://aka.ms/AIToolkit/doc)

## पुढे काय

परत जा [शिकण्याच्या मार्गावर](../README.md#your-learning-path) पुढे सुरू ठेवण्यासाठी
मुख्य धडे आणि सुरक्षा टप्पा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->