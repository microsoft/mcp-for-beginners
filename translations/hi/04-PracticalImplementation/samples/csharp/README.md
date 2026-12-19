# C# HTTP पर कैलकुलेटर

इस पाठ का लक्ष्य [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) आधिकारिक C# SDK 2.4.1 के साथ।

उपयोग करें [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) और पूरा repository clone। SDK सॉफ़्टवेयर बनाने के लिए उपकरणों और
लाइब्रेरी का एक समूह है। स्वचालित परीक्षण में एक helper साझा किया गया है
Module 03 के साथ, इसलिए केवल इस directory की प्रतिलिपि पर्याप्त नहीं है।

यह एक विकल्प है [व्यावहारिक कार्यान्वयन पाठ](../../README.md),
setup और downloads को छोड़कर अनुमानित 60–120 मिनट। पहले पूरा करें
[पहला सर्वर](../../../03-GettingStarted/01-first-server/README.md) पाठ
और .NET project चलाना सीखें।
आप HTTP पर कैलकुलेटर चलाएँगे, इसके tools कॉल करेंगे, और पहचानेंगे
रिमोट पहुँच के लिए आवश्यक अतिरिक्त नियंत्रण।

मानक input/output (`stdio`)के ज़रिए लॉन्च किए गए सर्वर के विपरीत, यह उदाहरण
HTTP पर स्थानीय रूप से सुनता है। नेटवर्क transport अपने आप सर्वर को
रिमोट रूप से उजागर करने के लिए सुरक्षित नहीं बनाता।

यह `src/Calculator` पहले के नमूने के arithmetic tools का फिर से उपयोग करता है
और जोड़ता है `next_five_prime_numbers`। यह उपयोग करता है `ModelContextProtocol.AspNetCore`
HTTP अनुरोधों को संभालने के लिए। prime-checking helper private है, tool के रूप में उजागर नहीं। prime tool 1,000,000 तक की शुरुआती संख्याएँ स्वीकार करता है;
इससे बड़ी संख्याओं पर tool error मिलता है। नकारात्मक इनपुट पर खोज 2 से शुरू होती है।
हर अनुरोध
अधिकतम 1,000 उम्मीदवारों की जाँच करता है और cancellation का समर्थन करता है, इसलिए
अत्यधिक इनपुट से अनंत खोज नहीं हो सकती।

ये [Aspire](https://aspire.dev/get-started/what-is-aspire/) परियोजनाएँ
स्थानीय सर्वर का समन्वय करती हैं और dashboard उपलब्ध कराती हैं। कैलकुलेटर सीधे चलाने के लिए Aspire आवश्यक नहीं है।
Discovery से client जान सकता है कि server किन चीज़ों का समर्थन करता है। SDK discovery और स्वतंत्र requests संभालता है: हर request में protocol विवरण और

आवश्यक HTTP
headers होते हैं। Header वह जानकारी है
जो HTTP request से जुड़ी होती है। मौजूदा protocol कोई `Mcp-Method`/`Mcp-Name` connection-level session स्थापित नहीं करता।
Azure के बिना build और test करें
repository root से:

## परीक्षण arithmetic जाँचते हैं और loopback HTTP पर आधिकारिक SDK client का उपयोग करते हैं,

जो आपकी मशीन पर ही रहता है। वे server को discover करते हैं, हर tool को सूचीबद्ध करते और कॉल करते हैं, और errors तथा HTTP headers जाँचते हैं। वे cache fields भी जाँचते हैं, जो

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

बताते हैं कि client किसी परिणाम का दोबारा उपयोग कर सकता है या नहीं। server
resources या prompts उजागर नहीं करता।
suite सीधे लॉन्च करता है
इसके बाद Aspire AppHost शुरू करता है और
इसके नियत HTTP address से होकर जाँचें दोहराता है।

यदि आप portable SDK उपयोग कर रहे हैं, तो इसे सेट करें `Calculator` इसके executable पर,
इसके installation directory पर, और उस directory को मौजूदा process के

आरंभ में जोड़ें। Aspire की child processes invoke करती हैं `DOTNET_HOST_PATH` अकेले SDK executable नहीं चुनता। मशीन-व्यापी `DOTNET_ROOT` सेटिंग में बदलाव न करें। `PATH`अपेक्षित सारांश: `dotnet`; `DOTNET_ROOT` केवल कैलकुलेटर को Aspire के बिना चलाने के लिए, इस directory से यह command उपयोग करें: `PATH`.

डिफ़ॉल्ट address है

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

। server केवल

```shell
dotnet run --project src/Calculator --launch-profile http
```

कॉन्फ़िगर किए गए स्थानीय Host names और addresses स्वीकार करता है। एक `http://127.0.0.1:5058/mcp`header उस
scheme, host, और उस page के port की पहचान करता है जिसने browser request शुरू की। एक request `Origin` इसे छोड़ सकती है
; यदि वह इसे देती है, तो इसका request के scheme और
address से मेल होना चाहिए। यह बिना authentication वाला स्थानीय demo है। दूरस्थ deployment से पहले जोड़ें `Origin`authorization और
उपयुक्त origin policy। सेट करें
अपने deployment hostname पर
के बजाय `AllowedHosts` परीक्षण करते समय terminal खुला रखें और server रोकने के लिए Ctrl+C दबाएँ। यदि
port व्यस्त है, तो दूसरी process रोकें या कोई दूसरा `*`.

loopback port configure करें, फिर अपने client में वही port उपयोग करें। यदि build में
SDK error आता है, तो जाँचें
कि आवश्यक SDK उपलब्ध है।
सर्वर को स्थानीय रूप से शुरू करें `dotnet --list-sdks` terminal में, यहाँ जाएँ

## directory।

1. सर्वर शुरू करने के लिए यह command चलाएँ: `04-PracticalImplementation/samples/csharp` प्रोफ़ाइल
1. को HTTPS certificate की ज़रूरत नहीं है। इसके बजाय डिफ़ॉल्ट

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   प्रोफ़ाइल का उपयोग करने के लिए, पहले .NET development certificate को इस command से trust करें `http` terminal में मुद्रित login link का उपयोग करके Aspire dashboard खोलें। `https` में `dotnet dev-certs https --trust`.

1. Resources
   सूची में, endpoint URL नोट करें **। port** standalone server के port से अलग हो सकता है। `calc-mcp`चल रहे कैलकुलेटर और उसके endpoint को दिखाने वाले Aspire dashboard का स्क्रीनशॉट।
   MCP Inspector के साथ Streamable HTTP का परीक्षण करें

   ![उपयोग करें](../../../../../translated_images/hi/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Node.js 26.14.0

और [source-built Inspector CLI](https://nodejs.org/) । जब
[standalone calculator चल रहा हो, दूसरा PowerShell terminal खोलें, सेट करें](../../README.md#inspector-cli-setup)उस setup में बताए अनुसार, और चलाएँ:
सूची में पाँच tools हैं; prime call यह लौटाता है
`INSPECTOR_CLI` वास्तविक dashboard endpoint का उपयोग करें और जोड़ें

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

यदि Aspire का परीक्षण कर रहे हैं `[11,13,17,19,23]`.
इसके बजाय। यदि connection विफल हो, तो पुष्टि करें कि server चल रहा है और `/mcp` port मेल खाता है।
VS Code में GitHub Copilot Chat के साथ परीक्षण करें
standalone server चलते हुए, VS Code में Copilot harness चुनें।

## चलाएँ

Chat: Open Customizations
चुनें **MCP Servers**, फिर **Add Server**, HTTP server चुनें और दर्ज करें **। चुनें**.
workspace-root `http://127.0.0.1:5058/mcp`यदि विकल्प दिया जाए तो destination, या
Global `.mcp.json` Copilot Global **अपनी व्यक्तिगत configuration के लिए।** >
**वैकल्पिक रूप से, इस entry को** workspace-root की object

या अपनी Copilot user configuration में जोड़ें। पहले से मौजूद entries को बनाए रखें; `mcpServers` देखें
`.mcp.json` configuration reference
फ़ाइल स्थानों और setup के लिए: [पुराना](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
editor-managed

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

का उपयोग करता है `.vscode/mcp.json` format का `servers` स्थानीय संगतता के लिए; पात्र definitions को Copilot तक भेजा जा सकता है, लेकिन
Copilot harness उस file को सीधे नहीं पढ़ता।
Chat में, "6780 के बाद 3 अभाज्य संख्याएँ" माँगें और यदि कहा जाए तो

tool call को मंज़ूरी दें। लौटाए गए मान जाँचें: tool पाँच primes लौटाता है, इसलिए
assistant को पहले तीन चुनने चाहिए। यदि tool उपलब्ध नहीं है, तो पुष्टि करें
कि server चल रहा है और server की स्थिति देखें
MCP Servers **के अंतर्गत।**.
केवल configuration जोड़ने से यह पुष्टि नहीं होती कि tool call काम करता है।
आप 111 के बाद सात primes भी माँग सकते हैं, या पूछ सकते हैं कि 24 लॉलीपॉप
तीन बच्चों में बराबर कैसे बाँटें, और देखें कि assistant कौन-से tools उपयोग करता है।

## Azure deployment पर विचार करें

स्थानीय परीक्षण Azure पर deploy नहीं करते और न ही live cloud calls का परीक्षण करते हैं। Deployment
से शुल्क लग सकते हैं। इस demo को सार्वजनिक रूप से
पहुँच योग्य बनाने से पहले authorization configure करें, और cloud व्यवहार अलग से जाँचें।

शामिल सामग्री `azure.yaml` Azure Container Apps deployment का वर्णन करती है, लेकिन
स्थानीय नमूना remote authentication या authorization प्रदान नहीं करता।
इसे इसी रूप में प्रकाशित न करें और उदाहरण deployment URL को अपना न मानें। अनुसरण करें
दूरस्थ deployment की [जाँच-सूची](../../README.md#secure-a-remote-deployment),
provisioning से पहले access controls configure और सत्यापित करें, और संसाधनों की सफ़ाई की व्यवस्था करें
।

## आगे क्या?

**जाँचें:** क्या HTTP address caller को इन tools का उपयोग करने की अनुमति देता है? नहीं।
HTTP requests ले जाता है; remotely accessible server को callers का
authentication करना और उनके operations को authorize करना भी आवश्यक है।

HTTP server arithmetic tools को स्थानीय रूप से उजागर करता है; केवल HTTP उन्हें
remote users के लिए सुरक्षित नहीं करता। वापस जाएँ [पाठ का अभ्यास](../../README.md#exercise)
या आगे बढ़ें [सर्वोत्तम अभ्यास](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->