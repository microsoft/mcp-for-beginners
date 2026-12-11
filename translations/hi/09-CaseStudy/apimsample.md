# केस अध्ययन: API Management में REST API को MCP सर्वर के रूप में दिखाएँ

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम। **समय:** 20–40 मिनट, खाता सेटअप और
क्लाउड प्रोविज़निंग को छोड़कर। पहले [दस्तावेज़ीकरण केस](./docs-mcp/README.md)
पूरा करें और [सुरक्षा](../02-Security/README.md) की समीक्षा करें। नीचे दिए गए निःशुल्क अभ्यास
के लिए केवल उदाहरण वाला परिदृश्य आवश्यक है; वैकल्पिक पोर्टल वॉकथ्रू
के लिए Azure सदस्यता, API Management इंस्टेंस, आयात की गई REST
API, VS Code और Copilot की पहुँच आवश्यक है। Azure संसाधनों पर शुल्क लग सकता है।

API एंडपॉइंट किसी ऑपरेशन का पता होता है। गेटवे API के सामने होता है और अनुरोधों पर कॉन्फ़िगर किए गए नियम लागू करता है।
API और अनुरोधों पर कॉन्फ़िगर किए गए नियम लागू करता है। JSON Web Token (JWT) में
प्राधिकरण के लिए उपयोग किए जाने वाले दावे हो सकते हैं; दर सीमा किसी समयावधि में अनुरोधों की संख्या को सीमित करती है।

## सीखने के उद्देश्य

- बताएँ कि गेटवे के ज़रिए API ऑपरेशन MCP टूल कैसे बनता है।
- केवल-पढ़ने वाला ऑपरेशन चुनें और उसकी पहुँच तथा दर-सीमा की ज़रूरतें पहचानें।

Azure API Management, API के सामने एक गेटवे रखता है। आपके
कॉन्फ़िगरेशन के आधार पर, यह क्रेडेंशियल जाँच सकता है, अनुरोधों की दर सीमित कर सकता है और
अनुरोधों को बैकएंड एंडपॉइंट तक रूट कर सकता है। यह
[AI गेटवे क्षमताएँ](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## MCP + Azure API Management क्यों?

MCP टूल किसी मौजूदा API ऑपरेशन का उपयोग कर सकता है। API Management चुने हुए
ऑपरेशनों को MCP सर्वर के ज़रिए उपलब्ध कराता है और आपके कॉन्फ़िगर किए गए गेटवे नीतियों को लागू करता है।

## अवलोकन

इस केस में यह देखा जाता है कि चुने हुए API ऑपरेशनों को MCP टूल के रूप में कैसे उपलब्ध कराया जाए।

वैकल्पिक पोर्टल प्रक्रिया में इन
[API Management निर्देशों](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
आपकी डिप्लॉयमेंट में लक्षित रिविज़न के समर्थन की अलग से जाँच करनी होगी।
Streamable HTTP एंडपॉइंट के लिए MCP 2026-07-28 समर्थन सत्यापित करने हेतु,
किसी सख्त आधुनिक SDK क्लाइंट का उपयोग करें
भेजने, `server/discover`जाँचने `supportedVersions`और उपयोग करके देखने के लिए
`tools/list` और केवल-पढ़ने वाले ऑपरेशन का उपयोग करें `tools/call`।
[दस्तावेज़ीकरण क्लाइंट](./docs-mcp/solution/python/README.md) दिखाता है
डिस्कवरी की सीमा; APIM डिप्लॉयमेंट के लिए अपना प्रमाणीकरण सेटअप भी आवश्यक है।

## मुख्य सुविधाएँ

- चुनें कि कौन-से ऑपरेशन टूल के रूप में उपलब्ध कराए जाएँ।
- उन ऑपरेशनों के लिए दर सीमा जैसी नीतियाँ कॉन्फ़िगर करें।

## डिप्लॉय किए बिना अभ्यास करें

ऐसे API की कल्पना करें जिसमें `GET /orders/{id}` और `DELETE /orders/{id}`हों। पहले टूल के लिए
केवल-पढ़ने वाला `GET` ऑपरेशन चुनें। उसके लिए आवश्यक ऑर्डर ID,
कॉल करने वाले की आवश्यक अनुमति और ऑर्डर
मौजूद न होने पर क्या होना चाहिए, यह लिख लें। दर सीमा क्षमता की रक्षा करती है, लेकिन पहुँच की अनुमति नहीं देती; स्पष्ट व्यावसायिक आवश्यकता और अनुमोदन के बिना डिलीट ऑपरेशन उपलब्ध न कराएँ।
स्पष्ट व्यावसायिक आवश्यकता और अनुमोदन के बिना डिलीट ऑपरेशन उपलब्ध न कराएँ।

## वैकल्पिक: API आयात करें

यदि आपके API Management इंस्टेंस में कोई API मौजूद नहीं है, तो इन निर्देशों का पालन करें
[बैकएंड API आयात और प्रकाशित करें](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## वैकल्पिक: API को MCP सर्वर के रूप में उपलब्ध कराएँ

API एंडपॉइंट उपलब्ध कराने के लिए, आइए इन चरणों का पालन करें:

1. Azure Portal पर जाएँ और इस पते पर जाएँ <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
अपने API Management इंस्टेंस पर जाएँ।

1. बाएँ मेनू में APIs चुनें > MCP Servers > + Create new MCP Server चुनें।

1. API में, MCP सर्वर के रूप में उपलब्ध कराने के लिए REST API चुनें।

1. टूल के रूप में उपलब्ध कराने के लिए एक या अधिक API Operations चुनें। आप सभी ऑपरेशन या केवल कुछ खास ऑपरेशन चुन सकते हैं।

    ![उपलब्ध कराने के लिए मेथड चुनें](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. चुनें **Create**.

1. मेनू विकल्प पर जाएँ **APIs** और **MCP Servers**, आपको यह दिखाई देना चाहिए:

    ![मुख्य पैनल में MCP सर्वर देखें](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP सर्वर बन गया है और API ऑपरेशन टूल के रूप में उपलब्ध करा दिए गए हैं। MCP सर्वर, MCP Servers पैन में सूचीबद्ध है। URL कॉलम में MCP सर्वर का एंडपॉइंट दिखता है, जिसका उपयोग आप परीक्षण के लिए या किसी क्लाइंट एप्लिकेशन में कर सकते हैं।

## वैकल्पिक: नीतियाँ कॉन्फ़िगर करें

नीतियाँ अनुरोधों पर लागू होने वाले XML नियम हैं। निम्न उदाहरण क्लाइंट IP पते के आधार पर कॉल सीमित करता है।
दर सीमा, प्रमाणीकरण या प्राधिकरण का विकल्प नहीं है।

MCP सर्वर पर दर सीमा नीति इस तरह सेट की जा सकती है:

1. पोर्टल में, APIs के अंतर्गत, चुनें **MCP Servers**.

1. आपने जो MCP सर्वर बनाया है, उसे चुनें।

1. बाएँ मेनू में, MCP के अंतर्गत, चुनें **Policies**.

1. नीति संपादक में वे नीतियाँ जोड़ें या संपादित करें जिन्हें आप MCP सर्वर के टूल पर लागू करना चाहते हैं। नीतियाँ XML फ़ॉर्मैट में परिभाषित होती हैं। उदाहरण के लिए, आप MCP सर्वर के टूल पर कॉल सीमित करने के लिए नीति जोड़ सकते हैं (इस उदाहरण में, हर क्लाइंट IP पते से 30 सेकंड में 5 कॉल)। यहाँ XML है जो दर सीमा लागू करेगा:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    यहाँ नीति संपादक की एक छवि है:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## इसे आज़माएँ

आइए सुनिश्चित करें कि हमारा MCP सर्वर अपेक्षा के अनुसार काम कर रहा है।

> [!NOTE]
> Azure API Management वर्तमान में इस सर्वर को Streamable
> HTTP `/mcp` एंडपॉइंट के ज़रिए उपलब्ध कराता है। पुराना HTTP+SSE `/sse` ट्रांसपोर्ट अब अप्रचलित है और
> इसका उपयोग केवल पुराने क्लाइंट के साथ किया जाना चाहिए।

VS Code में GitHub Copilot होस्ट एप्लिकेशन है; यह हर कॉन्फ़िगर किए गए सर्वर के लिए MCP क्लाइंट बनाता है। नेटिव सेटअप के लिए, उपयोग करें
और सहेजें **MCP: Add Server** को
सर्वर को **Copilot Global** या, विकल्प उपलब्ध होने पर, वर्कस्पेस रूट में सहेजें। `.mcp.json`.
ये नेटिव गंतव्य इस `mcpServers` स्कीमा का उपयोग करते हैं:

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

उपयोग न करें `.vscode/mcp.json` नए Copilot सेटअप के लिए। संपादक द्वारा प्रबंधित यह फ़ाइल
अप्रचलित Local harness के `servers` स्कीमा का उपयोग करती है। देखें
[VS Code की MCP कॉन्फ़िगरेशन गाइड](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
मौजूदा गंतव्यों और संगतता के विवरण के लिए।

यदि आपके APIM उत्पाद के लिए सदस्यता कुंजी आवश्यक है, तो कॉन्फ़िगर करें
**Ocp-Apim-Subscription-Key**. APIM का यह विशिष्ट पहुँच तंत्र
OAuth bearer token नहीं है। कुंजी को `Bearer` बिना किसी प्रीफ़िक्स के दें और उसे
किसी साझा कॉन्फ़िगरेशन फ़ाइल में न रखें। नेटिव कॉन्फ़िगरेशन किसी
पर्यावरण चर का संदर्भ दे सकता है:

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

सेट करें `APIM_KEY` Copilot होस्ट के लिए उपलब्ध वातावरण में। किसी
OAuth-सुरक्षित MCP डिप्लॉयमेंट के लिए, पालन करें
[APIM की MCP सुरक्षा मार्गदर्शिका](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
और [मौजूदा MCP प्राधिकरण विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
सदस्यता कुंजी उपयोगकर्ता प्राधिकरण का विकल्प नहीं है।

लिंक किए गए APIM स्क्रीनशॉट में संपादक द्वारा प्रबंधित पुराना सेटअप दिखाया गया है और यह मौजूदा Copilot UI से मेल न भी खा सकता है।
VS Code UI के चरणों और रिमोट एंडपॉइंट का इस पाठ में परीक्षण नहीं किया गया है।
इस पाठ में परीक्षण नहीं किया गया है।

### Agent मोड का उपयोग करें

नेटिव Copilot गंतव्य के ज़रिए सर्वर जोड़ने के बाद, Agent मोड खोलें
और देखें कि क्या उसके टूल सूचीबद्ध हैं। मौजूदा UI,
लिंक किए गए स्क्रीनशॉट से अलग हो सकता है, जिनमें पुराना सेटअप प्रवाह दिखाया गया है।

यहाँ की तरह एक Tools आइकन होना चाहिए, जहाँ आपके सर्वर के उपलब्ध कराए गए टूल सूचीबद्ध हों:

![सर्वर के टूल](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Tools आइकन पर क्लिक करें; आपको यहाँ जैसी टूल की सूची दिखनी चाहिए:

    ![टूल](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. टूल चलाने के लिए चैट में एक प्रॉम्प्ट लिखें। उदाहरण के लिए, यदि आपने ऑर्डर की जानकारी पाने वाला टूल चुना है, तो आप एजेंट से किसी ऑर्डर के बारे में पूछ सकते हैं। यहाँ एक उदाहरण प्रॉम्प्ट है:

    ```text
    get information from order 2
    ```

    अब आपको एक Tools आइकन दिखाई देगा, जिसमें टूल चलाने की पुष्टि माँगी जाएगी। जारी रखने के लिए चुनें; इसके बाद आपको यहाँ जैसा आउटपुट दिखना चाहिए:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## जाँच करें और समस्या निवारण करें

केवल-पढ़ने वाले ऑर्डर टूल से ऐसे ऑर्डर का जवाब मिलने की अपेक्षा करें जिसे पढ़ने के लिए कॉल करने वाला
अधिकृत हो, या ऑर्डर मौजूद न होने पर स्पष्ट त्रुटि मिलने की। सटीक जवाब
बैकएंड पर निर्भर करता है; उदाहरण वाला ऑर्डर ID मौजूद हो, इसकी गारंटी नहीं है।
यदि सर्वर VS Code में सूचीबद्ध नहीं है, तो URL और कॉन्फ़िगरेशन की जाँच करें
[VS Code की MCP कॉन्फ़िगरेशन गाइड](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
अस्वीकृत अनुरोध के लिए, APIM सदस्यता और प्राधिकरण नीति की जाँच करें;
कुंजियाँ कभी भी स्रोत-नियंत्रित फ़ाइलों में न चिपकाएँ। यदि डिस्कवरी विफल हो, तो
यह मानने के बजाय कि HTTP एंडपॉइंट मौजूदा है, डिप्लॉय किए गए गेटवे के समर्थित
प्रोटोकॉल संस्करण की पुष्टि करें।

## सारांश

गेटवे चुने हुए API ऑपरेशनों को टूल के रूप में उपलब्ध कराता है और कॉन्फ़िगर की गई
नीतियाँ लागू करता है। चयन, प्राधिकरण और दर सीमित करना अलग-अलग निर्णय हैं।
इस अभ्यास के लिए बनाए गए संसाधनों की ज़रूरत न रहने पर,
अपने संगठन की सफ़ाई और अवधारण नीतियों का पालन करते हुए उन्हें हटाएँ।


## संदर्भ

यहाँ जानें कि आप और क्या सीख सकते हैं:

- [Azure API Management और MCP पर ट्यूटोरियल](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python नमूना: Azure API Management का उपयोग करके रिमोट MCP सर्वर सुरक्षित करें (प्रायोगिक)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP क्लाइंट प्राधिकरण लैब](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [API आयात और प्रबंधन के लिए VS Code का Azure API Management एक्सटेंशन इस्तेमाल करें](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center में रिमोट MCP सर्वर पंजीकृत करें और खोजें](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) बेहतरीन रिपॉज़िटरी जिसमें Azure API Management की कई AI क्षमताएँ दिखाई गई हैं
- [AI Gateway वर्कशॉप](https://azure-samples.github.io/AI-Gateway/)  इसमें Azure Portal का उपयोग करने वाली वर्कशॉप हैं, जो AI क्षमताओं का मूल्यांकन शुरू करने का एक शानदार तरीका है।

## आगे क्या

- पिछला वैकल्पिक केस: [Azure DevOps और YouTube](./UpdateADOItemsFromYT.md)
- अगला वैकल्पिक केस: [सोशल पब्लिशिंग](./publora-social-publishing.md)
- यहाँ वापस जाएँ: [केस स्टडी का अवलोकन](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->