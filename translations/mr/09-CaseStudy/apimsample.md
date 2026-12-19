# केस स्टडी: API Management मध्ये REST API ला MCP सर्व्हर म्हणून उघड करणे

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम. **वेळ:** खाते सेटअप आणि
क्लाउड तरतूद वगळता २०–४० मिनिटे. आधी [दस्तऐवजीकरणातील केस](./docs-mcp/README.md)
पूर्ण करा आणि [सुरक्षा](../02-Security/README.md) आढावा घ्या. विनामूल्य सरावासाठी
खाली फक्त उदाहरणातील परिस्थिती आवश्यक आहे; पर्यायी पोर्टल मार्गदर्शनासाठी
Azure subscription, API Management instance, आयात केलेला REST
API, VS Code आणि Copilot प्रवेश आवश्यक आहे. Azure संसाधनांवर शुल्क लागू शकते.

API endpoint म्हणजे एखाद्या ऑपरेशनचा पत्ता. Gateway API च्या पुढे असतो आणि
विनंत्यांवर कॉन्फिगर केलेले नियम लागू करतो. JSON Web Token (JWT) मध्ये
अधिकृततेसाठी वापरले जाणारे दावे असू शकतात; दर मर्यादा ठरावीक कालावधीतील विनंत्यांची संख्या मर्यादित करते.

## अध्ययनाची उद्दिष्टे

- Gateway द्वारे API ऑपरेशन MCP टूल कसे बनते हे स्पष्ट करा.
- फक्त-वाचनीय ऑपरेशन निवडा आणि त्याच्या प्रवेशविषयक व दर-मर्यादेच्या गरजा ओळखा.

Azure API Management APIs च्या पुढे gateway ठेवते. तुमच्या
कॉन्फिगरेशननुसार, ते ओळखपत्रे तपासू शकते, विनंतीचा दर मर्यादित करू शकते आणि
विनंत्या बॅकएंड endpoint कडे वळवू शकते. त्यात
[AI gateway क्षमता](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## MCP + Azure API Management का?

MCP टूल विद्यमान API ऑपरेशन वापरू शकते. API Management निवडक
ऑपरेशन्स MCP सर्व्हरद्वारे उपलब्ध करून देते आणि तुम्ही कॉन्फिगर केलेली gateway धोरणे लागू करते.

## आढावा

या केस स्टडीत निवडक API ऑपरेशन्स MCP टूल्स म्हणून कशी उपलब्ध करायची हे पाहिले आहे.

पर्यायी पोर्टल कार्यपद्धतीसाठी
[API Management सूचना](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
तुमच्या डिप्लॉयमेंटमध्ये लक्ष्यित आवृत्तीला समर्थन आहे का, याची स्वतंत्रपणे चाचणी करणे आवश्यक आहे.
Streamable HTTP endpoint साठी MCP 2026-07-28 चे समर्थन पडताळण्यासाठी,
कठोर आधुनिक SDK क्लायंट वापरा
पाठवण्यासाठी `server/discover`, तपासण्यासाठी `supportedVersions`आणि वापरून पाहण्यासाठी
`tools/list` आणि फक्त-वाचनीय `tools/call`.
[दस्तऐवजीकरणातील क्लायंट](./docs-mcp/solution/python/README.md) दाखवतो
शोधाची सीमा; APIM डिप्लॉयमेंटसाठी स्वतःची प्रमाणीकरण व्यवस्था देखील आवश्यक आहे.

## मुख्य वैशिष्ट्ये

- टूल्स म्हणून कोणती ऑपरेशन्स उपलब्ध करायची ते निवडा.
- त्या ऑपरेशन्ससाठी दर मर्यादेसारखी धोरणे कॉन्फिगर करा.

## डिप्लॉय न करता सराव करा

समजा एका API मध्ये `GET /orders/{id}` आणि `DELETE /orders/{id}`आहेत. पहिल्या टूलसाठी
फक्त-वाचनीय `GET` ऑपरेशन निवडा. त्यासाठी आवश्यक ऑर्डर ID,
कॉल करणाऱ्याची आवश्यक परवानगी आणि ऑर्डर
नसल्यास काय व्हायला हवे, हे लिहून ठेवा. दर मर्यादा क्षमता सुरक्षित ठेवते, पण प्रवेशाची अधिकृतता देत नाही; स्पष्ट व्यावसायिक गरज आणि मंजुरीशिवाय डिलीट ऑपरेशन
उपलब्ध करू नका.

## पर्यायी: API आयात करा

तुमच्या API Management instance मध्ये API नसल्यास,
[बॅकएंड API आयात करा आणि प्रकाशित करा](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## पर्यायी: API ला MCP सर्व्हर म्हणून उघड करा

API endpoints उपलब्ध करण्यासाठी, पुढील पायऱ्या पाहूया:

1. Azure Portal वर जा आणि पुढील पत्त्यावर जा <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
तुमच्या API Management instance वर जा.

1. डाव्या मेनूमध्ये APIs निवडा > MCP Servers > + Create new MCP Server.

1. API मध्ये, MCP सर्व्हर म्हणून उघड करायचा REST API निवडा.

1. टूल्स म्हणून उपलब्ध करायची एक किंवा अधिक API Operations निवडा. तुम्ही सर्व ऑपरेशन्स किंवा फक्त काही विशिष्ट ऑपरेशन्स निवडू शकता.

    ![उघड करायच्या पद्धती निवडा](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. निवडा **Create**.

1. मेनूमधील पर्यायाकडे जा **APIs** आणि **MCP Servers**, तुम्हाला पुढील गोष्ट दिसली पाहिजे:

    ![मुख्य पटलात MCP Server पहा](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP सर्व्हर तयार झाला आहे आणि API ऑपरेशन्स टूल्स म्हणून उपलब्ध केली आहेत. MCP सर्व्हर MCP Servers पटलात दिसतो. URL स्तंभात MCP सर्व्हरचा endpoint दिसतो; चाचणीसाठी किंवा क्लायंट अनुप्रयोगामध्ये त्याला कॉल करता येते.

## पर्यायी: धोरणे कॉन्फिगर करा

धोरणे म्हणजे विनंत्यांवर लागू होणारे XML नियम. पुढील उदाहरण क्लायंट IP
पत्त्यानुसार कॉल मर्यादित करते. दर मर्यादा प्रमाणीकरण किंवा अधिकृततेची जागा घेत नाही.

MCP Server साठी दर-मर्यादा धोरण कसे सेट करायचे ते येथे दिले आहे:

1. पोर्टलमध्ये, APIs अंतर्गत, निवडा **MCP Servers**.

1. तुम्ही तयार केलेला MCP सर्व्हर निवडा.

1. डाव्या मेनूमध्ये, MCP अंतर्गत, निवडा **Policies**.

1. धोरण संपादकामध्ये, MCP सर्व्हरच्या टूल्सना लागू करायची धोरणे जोडा किंवा संपादित करा. धोरणे XML स्वरूपात परिभाषित केली जातात. उदाहरणार्थ, MCP सर्व्हरच्या टूल्सना होणारे कॉल मर्यादित करण्यासाठी तुम्ही धोरण जोडू शकता (या उदाहरणात, प्रत्येक क्लायंट IP पत्त्यासाठी ३० सेकंदांत ५ कॉल). दर-मर्यादा लागू करणारा XML असा आहे:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    धोरण संपादकाची प्रतिमा येथे आहे:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## वापरून पाहा

आपला MCP Server अपेक्षेप्रमाणे काम करत आहे याची खात्री करूया.

> [!NOTE]
> Azure API Management सध्या हा सर्व्हर Streamable
> HTTP `/mcp` endpoint द्वारे उपलब्ध करते. जुने HTTP+SSE `/sse` transport नापसंत केले गेले आहे आणि
> ते फक्त जुन्या क्लायंटसोबतच वापरावे.

VS Code with GitHub Copilot हे होस्ट ॲप्लिकेशन आहे; ते प्रत्येक कॉन्फिगर केलेल्या सर्व्हरसाठी MCP क्लायंट तयार करते. मूळ सेटअपसाठी, वापरा
आणि जतन करा **MCP: Add Server** आणि सर्व्हर जतन करा
सर्व्हर **Copilot Global** किंवा, पर्याय दिल्यास, workspace-root `.mcp.json`.
या मूळ गंतव्यस्थानांमध्ये पुढील `mcpServers` स्कीमा वापरला जातो:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

वापरू नका `.vscode/mcp.json` नवीन Copilot सेटअपसाठी. त्या संपादक-व्यवस्थापित फाइलमध्ये
ही `servers` नापसंत Local harness साठीची स्कीमा वापरली जाते. पाहा
[VS Code चे MCP कॉन्फिगरेशन मार्गदर्शक](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
सध्याची गंतव्यस्थाने आणि सुसंगततेच्या तपशीलांसाठी.

तुमच्या APIM उत्पादनासाठी subscription key आवश्यक असल्यास, कॉन्फिगर करा
**Ocp-Apim-Subscription-Key**. ही APIM-विशिष्ट प्रवेश पद्धत
OAuth bearer token नाही. की कोणताही `Bearer` उपसर्ग न लावता द्या आणि ती सामायिक कॉन्फिगरेशन फाइलमध्ये
साठवू नका. मूळ कॉन्फिगरेशनमध्ये पर्यावरण चलाचा संदर्भ देता येतो:
पर्यावरण चल:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

सेट करा `APIM_KEY` Copilot host साठी उपलब्ध असलेल्या वातावरणात. OAuth-संरक्षित
MCP डिप्लॉयमेंटसाठी, अनुसरा
[APIM चे MCP सुरक्षा मार्गदर्शन](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
आणि [सध्याचे MCP अधिकृतता विनिर्देशन](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
subscription key हा वापरकर्त्याच्या अधिकृततेचा पर्याय नाही.

लिंक केलेल्या APIM स्क्रीनशॉटमध्ये पूर्वीचा संपादक-व्यवस्थापित सेटअप दाखवला आहे आणि तो
सध्याच्या Copilot UI शी जुळेलच असे नाही. या धड्यात VS Code UI पायऱ्या आणि रिमोट endpoint
यांची चाचणी केलेली नाही.

### Agent मोड वापरा

मूळ Copilot गंतव्यस्थानाद्वारे सर्व्हर जोडल्यानंतर, Agent मोड उघडा
आणि त्याची टूल्स सूचीबद्ध आहेत का ते तपासा. सध्याचा UI लिंक केलेल्या
स्क्रीनशॉटपेक्षा वेगळा असू शकतो; त्यात पूर्वीचा सेटअप प्रवाह दाखवला आहे.

तुमच्या सर्व्हरवरील उपलब्ध टूल्स सूचीबद्ध असलेले Tools चिन्ह असे दिसले पाहिजे:

![सर्व्हरवरील टूल्स](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Tools चिन्हावर क्लिक करा; तुम्हाला अशा प्रकारे टूल्सची सूची दिसली पाहिजे:

    ![टूल्स](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. टूल सुरू करण्यासाठी चॅटमध्ये प्रॉम्प्ट द्या. उदाहरणार्थ, ऑर्डरची माहिती मिळवणारे टूल निवडले असल्यास, तुम्ही एजंटला ऑर्डरबद्दल विचारू शकता. प्रॉम्प्टचे उदाहरण:

    ```text
    get information from order 2
    ```

    आता टूल चालवण्याची परवानगी मागणारे Tools चिन्ह दिसेल. पुढे चालू ठेवण्यासाठी ते निवडा; त्यानंतर तुम्हाला असा आउटपुट दिसेल:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## तपासणी आणि समस्यानिवारण

फक्त-वाचनीय ऑर्डर टूलसाठी, कॉल करणाऱ्याला वाचण्याची
परवानगी असलेल्या ऑर्डरचे उत्तर किंवा ती अस्तित्वात नसल्यास स्पष्ट त्रुटी अपेक्षित ठेवा. नेमके उत्तर
बॅकएंडवर अवलंबून असते; उदाहरणातील ऑर्डर ID अस्तित्वात असेलच याची खात्री नाही.
VS Code मध्ये सर्व्हर दिसत नसल्यास, URL आणि कॉन्फिगरेशनची तुलना
[VS Code च्या MCP कॉन्फिगरेशन मार्गदर्शकाशी करा](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
विनंती नाकारल्यास, APIM subscription आणि अधिकृतता धोरण तपासा;
की कधीही स्रोत-नियंत्रित फाइलमध्ये पेस्ट करू नका. शोध अयशस्वी झाल्यास,
HTTP
endpoint सध्याचा आहे असे गृहीत धरण्याऐवजी डिप्लॉय केलेल्या gateway ची समर्थित प्रोटोकॉल आवृत्ती तपासा.

## सारांश

Gateway निवडक API ऑपरेशन्स टूल्स म्हणून उपलब्ध करून देते आणि कॉन्फिगर केलेली
धोरणे लागू करते. निवड, अधिकृतता आणि दर मर्यादा हे स्वतंत्र निर्णय आहेत.
या सरावासाठी तयार केलेली संसाधने यापुढे आवश्यक नसतील तेव्हा,
तुमच्या संस्थेच्या स्वच्छता आणि जतन धोरणांनुसार काढून टाका.


## संदर्भ

अधिक जाणून घेण्यासाठी पुढील माहिती पाहा:

- [Azure API Management आणि MCP वरील ट्यूटोरियल](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python नमुना: Azure API Management वापरून रिमोट MCP सर्व्हर सुरक्षित करा (प्रायोगिक)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP क्लायंट अधिकृतता प्रयोगशाळा](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [APIs आयात आणि व्यवस्थापित करण्यासाठी VS Code साठी Azure API Management विस्तार वापरा](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center मध्ये रिमोट MCP सर्व्हर नोंदणी करा आणि शोधा](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Azure API Management मधील अनेक AI क्षमता दाखवणारे उत्तम रेपो
- [AI Gateway कार्यशाळा](https://azure-samples.github.io/AI-Gateway/)  यात Azure Portal वापरणाऱ्या कार्यशाळा आहेत; AI क्षमतांचे मूल्यमापन सुरू करण्याचा हा उत्तम मार्ग आहे.

## पुढे काय

- मागील पर्यायी केस: [Azure DevOps आणि YouTube](./UpdateADOItemsFromYT.md)
- पुढील पर्यायी केस: [सोशल प्रकाशन](./publora-social-publishing.md)
- येथे परत जा: [केस स्टडींचा आढावा](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->