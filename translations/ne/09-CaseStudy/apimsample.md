# केस अध्ययन: API Management मा REST API लाई MCP सर्भरका रूपमा उपलब्ध गराउनुहोस्

यो पाठ निम्नलाई लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम। **समय:** खाता सेटअप र
क्लाउड स्रोतहरू उपलब्ध गराउने समयबाहेक २०–४० मिनेट। पहिले [दस्तावेजीकरणसम्बन्धी केस](./docs-mcp/README.md)
पूरा गर्नुहोस् र [सुरक्षा](../02-Security/README.md) समीक्षा गर्नुहोस्। तलको निःशुल्क अभ्यास
का लागि उदाहरण परिदृश्य मात्र आवश्यक छ; वैकल्पिक पोर्टल अभ्यासका
लागि Azure सदस्यता, API Management उदाहरण, आयात गरिएको REST
API, VS Code, र Copilot पहुँच आवश्यक पर्छ। Azure स्रोतहरूमा शुल्क लाग्न सक्छ।

API अन्तिमबिन्दु भनेको कुनै कार्यका लागि ठेगाना हो। गेटवे अनुरोधहरूमा कन्फिगर गरिएका नियमहरू
लागू गर्दै API को अगाडि बस्छ। JSON Web Token (JWT) मा
प्राधिकरणका लागि प्रयोग गरिने दाबीहरू हुन सक्छन्; दर सीमा भनेको निश्चित समयावधिभित्रका अनुरोधहरूमा तोकिएको सीमा हो।

## सिकाइका उद्देश्यहरू

- गेटवेमार्फत API कार्य कसरी MCP उपकरण बन्छ भनेर व्याख्या गर्नुहोस्।
- पढ्न-मात्र मिल्ने कार्य छान्नुहोस् र त्यसका पहुँच तथा दर-सीमासम्बन्धी आवश्यकता पहिचान गर्नुहोस्।

Azure API Management ले API हरूको अगाडि गेटवे राख्छ। तपाईंको
कन्फिगरेसनअनुसार यसले प्रमाणपत्रहरू जाँच्न, अनुरोधको दर सीमित गर्न र
पछाडिका अन्तिमबिन्दुहरूमा अनुरोध पठाउन सक्छ। यसले
[AI गेटवे क्षमताहरू](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## किन MCP + Azure API Management?

MCP उपकरणले विद्यमान API कार्य प्रयोग गर्न सक्छ। API Management ले चयन गरिएका
कार्यहरूलाई MCP सर्भरमार्फत उपलब्ध गराउँछ र तपाईंले कन्फिगर गरेका गेटवे नीतिहरू लागू गर्छ।

## अवलोकन

यस केसमा चयन गरिएका API कार्यहरूलाई MCP उपकरणका रूपमा कसरी उपलब्ध गराउने भन्नेबारे जानिन्छ।

वैकल्पिक पोर्टल प्रक्रियाका लागि
[API Management का निर्देशनहरू](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
तपाईंको डिप्लोयमेन्टले लक्ष्य संशोधनलाई समर्थन गर्छ कि गर्दैन भनेर छुट्टै परीक्षण गर्नुपर्छ।
Streamable HTTP अन्तिमबिन्दुका लागि MCP 2026-07-28 को समर्थन प्रमाणित गर्न,
आधुनिक कडा नियम पालना गर्ने SDK क्लाइन्ट
प्रयोग गरी पठाउनुहोस् `server/discover`, निरीक्षण गर्नुहोस् `supportedVersions`, र परीक्षण गर्नुहोस्
`tools/list` तथा पढ्न-मात्र मिल्ने `tools/call`।
[दस्तावेजीकरण क्लाइन्टले](./docs-mcp/solution/python/README.md) देखाउँछ
खोजको सीमा; APIM डिप्लोयमेन्टका लागि आफ्नै प्रमाणीकरण सेटअप पनि आवश्यक हुन्छ।

## मुख्य सुविधाहरू

- उपकरणका रूपमा उपलब्ध गराइने कार्यहरू छान्नुहोस्।
- ती कार्यहरूका लागि दर सीमा जस्ता नीतिहरू कन्फिगर गर्नुहोस्।

## डिप्लोय नगरी अभ्यास गर्नुहोस्

एउटा API मा `GET /orders/{id}` र `DELETE /orders/{id}`छन् भनी कल्पना गर्नुहोस्। पहिलो उपकरणका लागि
पढ्न-मात्र मिल्ने `GET` कार्य छान्नुहोस्। त्यसका लागि आवश्यक अर्डर ID,
कल गर्ने व्यक्तिलाई आवश्यक अनुमति, र अर्डर
नभेटिएमा के हुनुपर्छ भनेर टिपोट गर्नुहोस्। दर सीमाले क्षमता जोगाउँछ, तर पहुँचको अनुमति दिँदैन;
स्पष्ट व्यावसायिक आवश्यकता र स्वीकृतिबिना मेटाउने कार्य उपलब्ध नगराउनुहोस्।

## वैकल्पिक: API आयात गर्नुहोस्

यदि तपाईंको API Management उदाहरणमा API छैन भने,
[पछाडिको API आयात गरी प्रकाशित गर्ने](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## वैकल्पिक: API लाई MCP सर्भरका रूपमा उपलब्ध गराउनुहोस्

API अन्तिमबिन्दुहरू उपलब्ध गराउन, यी चरणहरू पालना गरौँ:

1. Azure Portal मा जानुहोस् र निम्न ठेगानामा जानुहोस् <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
आफ्नो API Management उदाहरणमा जानुहोस्।

1. बायाँ मेनुमा APIs छान्नुहोस् > MCP Servers > + Create new MCP Server।

1. API मा, MCP सर्भरका रूपमा उपलब्ध गराउन REST API छान्नुहोस्।

1. उपकरणका रूपमा उपलब्ध गराउन एक वा बढी API Operations छान्नुहोस्। तपाईं सबै कार्य वा केही निश्चित कार्य मात्र छान्न सक्नुहुन्छ।

    ![उपलब्ध गराउने विधिहरू छान्नुहोस्](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. छान्नुहोस् **बनाउनुहोस्**.

1. मेनु विकल्पमा जानुहोस् **APIs** र **MCP Servers**, तपाईंले निम्न देख्नुपर्छ:

    ![मुख्य प्यानमा MCP Server हेर्नुहोस्](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP सर्भर सिर्जना भएको छ र API कार्यहरू उपकरणका रूपमा उपलब्ध गराइएका छन्। MCP सर्भर MCP Servers प्यानमा सूचीबद्ध छ। URL स्तम्भमा MCP सर्भरको अन्तिमबिन्दु देखिन्छ, जसलाई तपाईं परीक्षणका लागि वा क्लाइन्ट अनुप्रयोगभित्रबाट कल गर्न सक्नुहुन्छ।

## वैकल्पिक: नीतिहरू कन्फिगर गर्नुहोस्

नीतिहरू अनुरोधहरूमा लागू हुने XML नियमहरू हुन्। निम्न उदाहरणले
क्लाइन्ट IP ठेगानाका आधारमा कलहरू सीमित गर्छ। दर सीमाले प्रमाणीकरण वा प्राधिकरणको ठाउँ लिँदैन।

आफ्नो MCP Server का लागि दर सीमा नीति यसरी सेटअप गर्न सक्नुहुन्छ:

1. पोर्टलमा, APIs अन्तर्गत **MCP Servers**.

1. तपाईंले सिर्जना गरेको MCP सर्भर छान्नुहोस्।

1. बायाँ मेनुमा, MCP अन्तर्गत **Policies**.

1. नीति सम्पादकमा, MCP सर्भरका उपकरणहरूमा लागू गर्न चाहेका नीतिहरू थप्नुहोस् वा सम्पादन गर्नुहोस्। नीतिहरू XML ढाँचामा परिभाषित गरिन्छन्। उदाहरणका लागि, MCP सर्भरका उपकरणहरूमा गरिने कलहरू सीमित गर्ने नीति थप्न सक्नुहुन्छ (यस उदाहरणमा, प्रत्येक क्लाइन्ट IP ठेगानाबाट ३० सेकेन्डमा ५ कल)। दर सीमित गर्ने XML यस्तो छ:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    नीति सम्पादकको तस्बिर यहाँ छ:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## प्रयोग गरेर हेर्नुहोस्

हाम्रो MCP Server ले अपेक्षाअनुसार काम गरिरहेको छ भनी सुनिश्चित गरौँ।

> [!NOTE]
> Azure API Management ले हाल यो सर्भर Streamable
> HTTP `/mcp` अन्तिमबिन्दुमार्फत उपलब्ध गराउँछ। पुरानो HTTP+SSE `/sse` ट्रान्सपोर्ट प्रयोगबाट हटाइएको छ र
> पुराना क्लाइन्टहरूसँग मात्र प्रयोग गर्नुपर्छ।

VS Code र GitHub Copilot होस्ट अनुप्रयोग हुन्; यसले कन्फिगर गरिएका प्रत्येक सर्भरका लागि MCP क्लाइन्ट
सिर्जना गर्छ। नेटिभ सेटअपका लागि, **MCP: Add Server** प्रयोग गर्नुहोस् र
सर्भरलाई **Copilot Global** मा, वा विकल्प देखिएमा, कार्यस्थानको मूल `.mcp.json`.
स्थानमा सुरक्षित गर्नुहोस्। यी नेटिभ गन्तव्यहरूले `mcpServers` स्किमा प्रयोग गर्छन्:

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

नयाँ Copilot सेटअपका लागि `.vscode/mcp.json` प्रयोग नगर्नुहोस्। त्यो सम्पादकद्वारा व्यवस्थित फाइलले
बन्द गरिएको Local harness को `servers` स्किमा प्रयोग गर्छ। हेर्नुहोस्
[VS Code को MCP कन्फिगरेसन मार्गदर्शिका](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
हालका गन्तव्यहरू र अनुकूलतासम्बन्धी विवरणका लागि।

यदि तपाईंको APIM उत्पादनका लागि सदस्यता कुञ्जी आवश्यक छ भने, कन्फिगर गर्नुहोस्
**Ocp-Apim-Subscription-Key**. यो APIM-विशेष पहुँच विधि
OAuth bearer token होइन। कुञ्जीलाई `Bearer` उपसर्गबिना उपलब्ध गराउनुहोस् र
यसलाई साझा कन्फिगरेसन फाइलमा नराख्नुहोस्। नेटिभ कन्फिगरेसनले एउटा
वातावरण चर सन्दर्भ गर्न सक्छ:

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

सेट गर्नुहोस् `APIM_KEY` Copilot होस्टका लागि उपलब्ध वातावरणमा।
OAuth-सुरक्षित MCP डिप्लोयमेन्टका लागि,
[APIM को MCP सुरक्षा मार्गदर्शन](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
र [हालको MCP प्राधिकरण विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
पालना गर्नुहोस्; सदस्यता कुञ्जीले प्रयोगकर्ता प्राधिकरणको ठाउँ लिन सक्दैन।

लिङ्क गरिएका APIM स्क्रिनसटहरूले पहिलेको सम्पादक-व्यवस्थित सेटअप देखाउँछन् र
हालको Copilot UI सँग मेल नखान सक्छन्। यस पाठमा VS Code UI का चरणहरू र टाढाको अन्तिमबिन्दु
परीक्षण गरिएका छैनन्।

### Agent mode प्रयोग गर्नुहोस्

नेटिभ Copilot गन्तव्यमार्फत सर्भर थपेपछि, Agent mode खोल्नुहोस्
र त्यसका उपकरणहरू सूचीबद्ध छन् कि छैनन् जाँच्नुहोस्। हालको UI
लिङ्क गरिएका स्क्रिनसटभन्दा फरक हुन सक्छ; ती स्क्रिनसटहरूले पहिलेको सेटअप प्रक्रिया देखाउँछन्।

तलजस्तै Tools आइकन देखिनुपर्छ, जहाँ तपाईंको सर्भरबाट उपलब्ध गराइएका उपकरणहरू सूचीबद्ध हुन्छन्:

![सर्भरका उपकरणहरू](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Tools आइकनमा क्लिक गर्नुहोस्; तलजस्तै उपकरणहरूको सूची देखिनुपर्छ:

    ![उपकरणहरू](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. उपकरण चलाउन च्याटमा एउटा प्रम्प्ट लेख्नुहोस्। उदाहरणका लागि, यदि तपाईंले अर्डरबारे जानकारी प्राप्त गर्ने उपकरण छान्नुभएको छ भने, एजेन्टलाई अर्डरबारे सोध्न सक्नुहुन्छ। प्रम्प्टको एउटा उदाहरण यस्तो छ:

    ```text
    get information from order 2
    ```

    अब तपाईंलाई उपकरण चलाउन अनुमति माग्ने Tools आइकन देखाइनेछ। उपकरण चलाउन जारी राख्न छान्नुहोस्; त्यसपछि तलजस्तै नतिजा देखिनुपर्छ:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## जाँच र समस्या समाधान

पढ्न-मात्र मिल्ने अर्डर उपकरणले कल गर्ने व्यक्तिलाई पढ्न अनुमति भएको अर्डरका लागि जवाफ
दिनुपर्छ, वा अर्डर नभए स्पष्ट त्रुटि देखाउनुपर्छ। ठ्याक्कै कस्तो जवाफ आउँछ भन्ने कुरा
पछाडिको प्रणालीमा निर्भर गर्छ; उदाहरणको अर्डर ID अवश्य अस्तित्वमा हुन्छ भन्ने छैन।
यदि VS Code मा सर्भर सूचीबद्ध छैन भने, URL र कन्फिगरेसनलाई
[VS Code को MCP कन्फिगरेसन मार्गदर्शिका](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
सँग जाँच्नुहोस्। अनुरोध अस्वीकार भएमा APIM सदस्यता र प्राधिकरण नीति जाँच्नुहोस्;
कुञ्जीहरू स्रोत-नियन्त्रण गरिएका फाइलहरूमा कहिल्यै टाँस्नुहुँदैन। खोज असफल भएमा,
HTTP
अन्तिमबिन्दु हालको हो भनेर अनुमान गर्नुको सट्टा डिप्लोय गरिएको गेटवेले समर्थन गर्ने प्रोटोकल संस्करण जाँच्नुहोस्।

## सारांश

गेटवेले चयन गरिएका API कार्यहरूलाई उपकरणका रूपमा उपलब्ध गराउँछ र कन्फिगर गरिएका
नीतिहरू लागू गर्छ। चयन, प्राधिकरण र दर सीमा छुट्टाछुट्टै निर्णय हुन्।
यो अभ्यासका लागि सिर्जना गरिएका कुनै पनि स्रोतहरू आवश्यक नपरेपछि हटाउनुहोस्;
यसका लागि आफ्नो संस्थाका सफाइ र अवधारण नीतिहरू पालना गर्नुहोस्।


## सन्दर्भहरू

थप जान्नका लागि यहाँ हेर्नुहोस्:

- [Azure API Management र MCP सम्बन्धी ट्युटोरियल](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python नमुना: Azure API Management प्रयोग गरी टाढाका MCP सर्भरहरू सुरक्षित गर्नुहोस् (प्रयोगात्मक)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP क्लाइन्ट प्राधिकरण प्रयोगशाला](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [API आयात र व्यवस्थापन गर्न VS Code का लागि Azure API Management एक्सटेन्सन प्रयोग गर्नुहोस्](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center मा टाढाका MCP सर्भरहरू दर्ता गर्नुहोस् र खोज्नुहोस्](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Azure API Management का धेरै AI क्षमताहरू देखाउने उत्कृष्ट रिपोजिटरी
- [AI Gateway कार्यशालाहरू](https://azure-samples.github.io/AI-Gateway/)  यसमा Azure Portal प्रयोग गर्ने कार्यशालाहरू छन्, जुन AI क्षमताहरूको मूल्याङ्कन सुरु गर्ने उत्कृष्ट तरिका हो।

## अब के गर्ने

- अघिल्लो वैकल्पिक केस: [Azure DevOps र YouTube](./UpdateADOItemsFromYT.md)
- अर्को वैकल्पिक केस: [सामाजिक प्रकाशन](./publora-social-publishing.md)
- यहाँ फर्कनुहोस्: [केस अध्ययनहरूको अवलोकन](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->