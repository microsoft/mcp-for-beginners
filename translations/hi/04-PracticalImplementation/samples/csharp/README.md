# C# HTTP के माध्यम से कैलकुलेटर

यह पाठ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) आधिकारिक C# SDK 2.4.1 के साथ।

इस्तेमाल करें [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) और repository का पूरा clone। SDK सॉफ़्टवेयर बनाने के लिए टूल और
लाइब्रेरी का एक सेट है। स्वचालित परीक्षण,
Module 03 के साथ एक सहायक साझा करता है, इसलिए केवल इस directory को कॉपी करना पर्याप्त नहीं है।

यह एक विकल्प है [व्यावहारिक कार्यान्वयन पाठ](../../README.md),
जिसमें setup और downloads को छोड़कर 60–120 मिनट लगने का अनुमान है। पहले पूरा करें
[पहले सर्वर वाला](../../../03-GettingStarted/01-first-server/README.md) पाठ
और .NET project चलाना सीखें।
आप कैलकुलेटर को HTTP के माध्यम से चलाएँगे, उसके टूल कॉल करेंगे, और उन
अतिरिक्त नियंत्रणों की पहचान करेंगे जो दूरस्थ पहुँच के लिए आवश्यक हैं।

मानक इनपुट/आउटपुट के माध्यम से लॉन्च किए गए सर्वर के विपरीत (`stdio`), यह उदाहरण
स्थानीय रूप से HTTP पर अनुरोध सुनता है। नेटवर्क ट्रांसपोर्ट से सर्वर अपने-आप
दूरस्थ रूप से उपलब्ध कराने के लिए सुरक्षित नहीं हो जाता।

यह `src/Calculator` project, पहले के sample के अंकगणितीय टूल फिर से इस्तेमाल करता है
और जोड़ता है `next_five_prime_numbers`। यह HTTP अनुरोधों को संभालने के लिए `ModelContextProtocol.AspNetCore`
का इस्तेमाल करता है। इसका अभाज्य संख्या जाँचने वाला सहायक private है, न कि
टूल के रूप में उपलब्ध।

ये [Aspire](https://aspire.dev/get-started/what-is-aspire/) projects
स्थानीय सर्वर को व्यवस्थित करते हैं और एक dashboard देते हैं। कैलकुलेटर को सीधे
चलाने के लिए Aspire आवश्यक नहीं है।

खोज सुविधा से client पता लगा सकता है कि सर्वर किन चीज़ों का समर्थन करता है। SDK
खोज और स्वतंत्र अनुरोधों को संभालता है: हर अनुरोध में protocol का विवरण और
आवश्यक HTTP `Mcp-Method`/`Mcp-Name` headers होते हैं। Header वह जानकारी है
जो HTTP अनुरोध के साथ जुड़ी होती है। मौजूदा protocol
कनेक्शन-स्तर का session स्थापित नहीं करता।

## Azure के बिना build और परीक्षण करें

repository के root से:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

परीक्षण अंकगणित की जाँच करते हैं और loopback HTTP पर आधिकारिक SDK client का इस्तेमाल करते हैं,
जो आपकी मशीन तक सीमित रहता है। वे सर्वर का पता लगाते हैं, हर
टूल को सूचीबद्ध करके कॉल करते हैं, और errors तथा HTTP headers की जाँच करते हैं। वे cache fields भी जाँचते हैं, जो
बताते हैं कि client किसी नतीजे का दोबारा इस्तेमाल कर सकता है या नहीं। सर्वर
resources या prompts उपलब्ध नहीं कराता।

यह suite सीधे `Calculator` लॉन्च करती है, फिर Aspire AppHost शुरू करती है और
इसके दिए गए HTTP address के ज़रिए जाँच दोहराती है।

अगर आप portable SDK का इस्तेमाल कर रहे हैं, तो `DOTNET_HOST_PATH` को उसके executable पर सेट करें, `DOTNET_ROOT` को उसकी installation directory पर सेट करें, और उस directory को मौजूदा process के `PATH`में सबसे आगे जोड़ें। Aspire की child processes केवल `dotnet`; `DOTNET_ROOT` को invoke करती हैं; इससे SDK executable नहीं चुना जाता। मशीन-व्यापी `PATH`.

अपेक्षित सारांश:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Aspire के बिना केवल कैलकुलेटर चलाने के लिए, इस directory से यह command इस्तेमाल करें:

```shell
dotnet run --project src/Calculator --launch-profile http
```

डिफ़ॉल्ट address है `http://127.0.0.1:5058/mcp`। सर्वर केवल
कॉन्फ़िगर किए गए स्थानीय Host नाम और addresses स्वीकार करता है। `Origin` header उस
scheme, host और port की पहचान करता है जिस page से browser अनुरोध शुरू हुआ था। अनुरोध में
न हो सकता है `Origin`; अगर यह दिया गया हो, तो इसे अनुरोध के scheme और
address से मेल खाना चाहिए। यह बिना authentication वाला स्थानीय demo है। दूरस्थ deployment से पहले
authorization और
उपयुक्त origin policy जोड़ें। `AllowedHosts` को अपने deployment hostname पर सेट करें,
इसके बजाय `*`.

परीक्षण करते समय terminal खुला रखें और सर्वर रोकने के लिए Ctrl+C दबाएँ। अगर
port व्यस्त है, तो दूसरी process रोकें या कोई अलग
loopback port कॉन्फ़िगर करें, फिर अपने client में वही port इस्तेमाल करें। अगर build में
SDK error आए, तो आवश्यक SDK के लिए `dotnet --list-sdks` देखें।

## सर्वर को स्थानीय रूप से शुरू करें

1. किसी terminal में, `04-PracticalImplementation/samples/csharp` directory पर जाएँ।
1. सर्वर शुरू करने के लिए यह command चलाएँ:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   इस `http` profile को HTTPS certificate की आवश्यकता नहीं है। इसके बजाय डिफ़ॉल्ट `https` profile इस्तेमाल करने के लिए, पहले .NET development certificate को इस command से trust करें `dotnet dev-certs https --trust`.

1. terminal में छपे login link का इस्तेमाल करके Aspire dashboard खोलें।
   में **Resources** सूची में, `calc-mcp`का endpoint URL नोट करें। इसका port
   standalone server के port से अलग हो सकता है।

   ![चलते हुए कैलकुलेटर और उसके endpoint को दिखाने वाले Aspire dashboard का स्क्रीनशॉट।](../../../../../translated_images/hi/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## MCP Inspector के साथ Streamable HTTP का परीक्षण करें

इस्तेमाल करें [Node.js 26.14.0](https://nodejs.org/) और
[source से बनाया गया Inspector CLI](../../README.md#inspector-cli-setup)। जब
standalone calculator चल रहा हो, तो दूसरा PowerShell terminal खोलें,
`INSPECTOR_CLI` जैसा कि setup में बताया गया है, उसे सेट करें और यह चलाएँ:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

इस सूची में पाँच टूल हैं; prime call यह लौटाता है `[11,13,17,19,23]`.
dashboard का वास्तविक endpoint इस्तेमाल करें और अंत में `/mcp` जोड़ें, अगर Aspire का परीक्षण कर रहे हों
। अगर connection विफल हो, तो पुष्टि करें कि सर्वर चल रहा है और
port मेल खाता है।

## VS Code में GitHub Copilot Chat के साथ परीक्षण करें

standalone server चलने पर, VS Code में Copilot harness चुनें।
चलाएँ **Chat: Open Customizations**, चुनें **MCP Servers**, फिर **Add Server**.
HTTP server चुनें और यह दर्ज करें `http://127.0.0.1:5058/mcp`।
workspace-root `.mcp.json` destination चुनें, अगर विकल्प दिया जाए, या **Global** >
**Copilot Global** अपनी व्यक्तिगत configuration के लिए चुनें।

इसके बजाय, यह entry `mcpServers` object में, workspace-root
`.mcp.json` में या अपनी Copilot user configuration में जोड़ें। मौजूदा entries को बनाए रखें;
देखें [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
file के स्थानों और setup के लिए:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

पुराना `.vscode/mcp.json` editor द्वारा प्रबंधित `servers` format इस्तेमाल करता है
Local compatibility के लिए; पात्र definitions को Copilot तक भेजा जा सकता है, लेकिन
Copilot harness उस file को सीधे नहीं पढ़ता।

chat में, "6780 के बाद 3 अभाज्य संख्याएँ" माँगें और संकेत मिलने पर tool call को मंज़ूरी दें।
लौटाए गए मान जाँचें: tool पाँच अभाज्य संख्याएँ लौटाता है, इसलिए
assistant को पहली तीन चुननी चाहिए। अगर tool उपलब्ध न हो, तो पुष्टि करें
कि server चल रहा है और इसकी स्थिति **MCP Servers**.
में देखें।
आप 111 के बाद सात अभाज्य संख्याएँ भी माँग सकते हैं, या पूछ सकते हैं कि 24 टॉफ़ियाँ
तीन बच्चों में बराबर कैसे बाँटी जाएँ, और देख सकते हैं कि assistant कौन-से tools इस्तेमाल करता है।

## Azure पर deployment करने पर विचार करें

स्थानीय परीक्षण Azure पर deployment नहीं करते और न ही live cloud calls चलाते हैं। Deployment
से शुल्क लग सकता है। इस demo को सार्वजनिक रूप से
पहुँच योग्य बनाने से पहले authorization कॉन्फ़िगर करें, और cloud व्यवहार की अलग से पुष्टि करें।

शामिल `azure.yaml` Azure Container Apps deployment का विवरण देता है, लेकिन
स्थानीय sample में दूरस्थ authentication या authorization उपलब्ध नहीं है।
इसे ज्यों का त्यों प्रकाशित न करें और न ही किसी उदाहरण के deployment URL को अपना बताकर इस्तेमाल करें। इन निर्देशों का पालन करें
और [दूरस्थ deployment की जाँच-सूची](../../README.md#secure-a-remote-deployment),
पहुँच नियंत्रण कॉन्फ़िगर और सत्यापित करें, और
provisioning से पहले संसाधनों की सफ़ाई की व्यवस्था करें।

## आगे क्या?

**जाँचें:** क्या HTTP address किसी caller को इन tools का इस्तेमाल करने की अनुमति देता है? नहीं।
HTTP अनुरोधों को पहुँचाता है; दूरस्थ रूप से उपलब्ध server को callers की पहचान
सत्यापित करनी होती है और उनके कार्यों को अधिकृत करना होता है।

HTTP server अंकगणितीय tools को स्थानीय रूप से उपलब्ध कराता है; केवल HTTP उन्हें
दूरस्थ उपयोगकर्ताओं के लिए सुरक्षित नहीं बनाता। वापस जाएँ [पाठ के अभ्यास पर](../../README.md#exercise)
या आगे बढ़ें [सर्वोत्तम प्रथाओं पर](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->