# Foundry Toolbox क्या है?

**वैकल्पिक – क्लाउड आवश्यक.** यह पाठ निःशुल्क शुरुआती ट्रैक का हिस्सा नहीं है।

**स्तर:** मध्यवर्ती; वैकल्पिक। **अनुमानित समय:** 15 मिनट
व्यावहारिक चरणों के लिए, यदि आपके पास पहले से toolbox है; इसमें
पढ़ना शामिल करने पर कुल 30–45 मिनट। **पूर्वापेक्षा:** [क्लाइंट बनाएँ](../02-client/README.md),
[सर्वर का निरीक्षण और डीबग करें](../13-mcp-inspector/README.md)और
[Toolkit बनाम Toolbox बनाम bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**वैकल्पिक पथ:** के बाद [सर्वर का निरीक्षण और डीबग करें](../13-mcp-inspector/README.md);
फिर वापस लौटें [सीखने के पथ पर](../README.md#your-learning-path).

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधन).** आपको Azure सदस्यता, एक
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> प्रोजेक्ट जिसमें toolbox हो, और एक परिनियोजित मॉडल चाहिए। इन संसाधनों के उपलब्ध रहने के दौरान इनका खर्च हो सकता है।
> यदि आप निःशुल्क शुरुआती ट्रैक का पालन कर रहे हैं, तो यह पाठ छोड़ दें;
> पाठ्यक्रम के आगे के किसी भी भाग के लिए इसकी आवश्यकता नहीं है।

<!-- Separate callouts. -->

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट किए गए endpoint से जुड़ी सावधानी:** यह लक्ष्य इस पाठ्यक्रम के स्थानीय कोड और
टूलिंग पर लागू होता है, Microsoft की होस्ट की गई सेवा पर नहीं। यह पाठ यह प्रमाणित नहीं करता कि होस्ट किया गया Foundry Toolbox endpoint MCP का कौन-सा
संशोधन उपयोग करता है, और पाठ्यक्रम ने उस endpoint का इसके अनुरूप परीक्षण नहीं किया है
। किसी भी `2026-07-28`व्यवहार पर `2026-07-28`
भरोसा करने से पहले
[Foundry Toolbox दस्तावेज़](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
और उस प्रोटोकॉल संस्करण की जाँच करें जिस पर आपका क्लाइंट वास्तव में सहमति करता है;
[चरण 3 की स्क्रिप्ट](#step-3-list-tools-with-python) इसे दिखाती है। प्रगति दर्ज करें
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## काम पूरा होने पर संसाधन साफ़ करें

यह पाठ केवल toolbox से डेटा पढ़ता है, इसलिए यह कोई संसाधन नहीं बनाता। यदि आपने
इस पाठ के लिए ही toolbox या प्रोजेक्ट बनाया है, तो बाद में उसे हटा दें ताकि
उसका शुल्क देना बंद हो जाए:

1. अपने shell से access token हटाएँ (देखें [चरण 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell में, या `unset TOKEN` bash में।
2. toolbox को हटाने के लिए
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 या उसके बाद के संस्करण का उपयोग करें, जिसमें `microsoft.foundry` एक्सटेंशन हो), या इसे हटाएँ
   Foundry Toolkit के Toolboxes टैब से:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   toolbox हटाने के बाद उसका endpoint काम करना बंद कर देता है।
3. यदि आपने केवल इस पाठ के लिए कोई resource group बनाया है, तो Azure पोर्टल में
   resource group हटाएँ, या प्रोजेक्ट फ़ोल्डर से `azd down` कमांड चलाएँ, जहाँ से
   उसे बनाया गया था। `azd down` यह उस resource
   group की हर चीज़ को हमेशा के लिए हटा देता है, इसलिए इसे किसी साझा या मौजूदा प्रोजेक्ट पर न चलाएँ। देखें
   [संसाधन साफ़ करें](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## आप क्या सीखेंगे

इस पाठ के अंत तक, आप यह कर सकेंगे:

- समझाना कि Foundry toolbox क्या है और इसमें किस प्रकार के टूल समूहित किए जा सकते हैं।
- वर्णन करना कि एजेंट toolbox से कैसे जुड़ते हैं।
- Microsoft Entra ID से साइन इन करना और MCP Inspector
  और Python MCP क्लाइंट के साथ toolbox के टूल सूचीबद्ध करना।
- समझाना कि क्यों `require_approval=always` अपने आप किसी टूल कॉल को नहीं रोकता।

## Toolkit, Toolbox और bridge अलग-अलग चीज़ें हैं

**Foundry Toolkit** एक VS Code एक्सटेंशन है। **Foundry Toolbox** एक प्रबंधित
Foundry प्रोजेक्ट में MCP endpoint है; इसी पर यह पाठ केंद्रित है।
**MCP bridge** में [पाठ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
एक पाठ्यक्रम पैटर्न है, जिसमें आपका अपना कोड MCP टूल एजेंट को देता है। देखें
यह [तुलना तालिका](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) और
शब्दावली [भी।](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox क्या है?

एक [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
टूलों का सुव्यवस्थित समूह है, जिसे Foundry इस माध्यम से उपलब्ध कराता है **एक MCP-संगत
endpoint के ज़रिए।**. इसे Foundry प्रोजेक्ट में एक बार बनाएँ; फिर पहुँच रखने वाला कोई भी एजेंट या MCP क्लाइंट इसके टूल खोज और उपयोग कर सकता है। प्रत्येक टूल के क्रेडेंशियल
प्रोजेक्ट कनेक्शन में रहते हैं, आपके एजेंट के कोड में नहीं।
प्रत्येक टूल परिवर्तन से एक अपरिवर्तनीय

संस्करण बनता है। **पहला संस्करण**. बन जाता है
; एजेंटों द्वारा उन्हें `default_version`देखे जाने से पहले बाद के संस्करणों को सक्रिय करना आवश्यक है।
टूलबॉक्स के समूह में शामिल किए जा सकने वाले टूल प्रकार

### toolbox में समूहित किए जा सकने वाले टूल प्रकार

इसके अनुसार [समर्थित टूलों की सूची](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
एक toolbox में ये चीज़ें साथ हो सकती हैं:

- [MCP सर्वर](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  इनमें शामिल हैं [connector namespaces द्वारा संचालित प्रबंधित MCP सर्वर](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**पूर्वावलोकन**)
- [OpenAPI टूल](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [एजेंट-से-एजेंट (A2A) टूल](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [वेब खोज](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)कोड इंटरप्रेटर, फ़ाइल खोज, ब्राउज़र
  ऑटोमेशन, Fabric IQ, Work IQ और रिमाइंडर टूल
- [टूल खोज](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  जो जोड़ता है `tool_search` और `call_tool` बड़े toolboxes के लिए सहायक सुविधाएँ
- [कौशल](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**पूर्वावलोकन**)

कुछ एजेंट टूल toolbox में शामिल नहीं किए जा सकते, जिनमें शामिल हैं
[फ़ंक्शन कॉलिंग](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
हर क्षेत्र या हर मॉडल में सभी प्रकार के टूल उपलब्ध नहीं होते।

## toolbox एजेंटों से कैसे जुड़ता है

toolbox एक MCP सर्वर है, जिस तक Streamable HTTP के ज़रिए पहुँचा जाता है। कॉल करने वाले यह भेजते हैं
scope के लिए Microsoft Entra bearer token `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*पाठ का वैकल्पिक वर्णन:* कोई एजेंट या MCP क्लाइंट Entra token के साथ MCP अनुरोध एक toolbox endpoint को भेजता है। toolbox हर कॉल को संबंधित
MCP सर्वर, OpenAPI टूल, A2A एजेंट या अंतर्निहित टूल तक पहुँचाता है और इसके लिए
प्रोजेक्ट के कनेक्शन में संग्रहीत क्रेडेंशियल का उपयोग करता है।
जुड़ने के आम तरीके:

होस्ट किए गए एजेंट

- **Microsoft द्वारा अनुरक्षित** के साथ
  [Python और .NET इंटीग्रेशन](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (देखें [होस्ट किए गए एजेंट](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** के साथ [Foundry Toolbox को LangChain के साथ उपयोग करें](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **कोई भी MCP क्लाइंट**, जैसे MCP Inspector या इस
  पाठ में Python क्लाइंट, यह जाँचने के लिए कि toolbox कौन-से टूल उपलब्ध कराता है।

toolbox के दो [endpoint पैटर्न होते हैं](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| भूमिका | Endpoint | इसका उपयोग |
| --- | --- | --- |
| उपभोक्ता | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | एजेंटों को जोड़ें; यह हमेशा `default_version` |
| डेवलपर | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | किसी विशिष्ट संस्करण को सक्रिय करने से पहले उसका परीक्षण करें |

`{project_endpoint}` इस तरह दिखता है
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### अनुमोदन की ज़िम्मेदारी आपके एजेंट की है

toolbox किसी टूल को चिह्नित कर सकता है `require_approval=always`. Endpoint **उस टूल के लिए कॉल को
नहीं** `tools/call` रोकता: एजेंट फिर भी किसी से पूछे बिना उसे कॉल कर सकता है। आपके एजेंट के अपने कोड को उपयोगकर्ता को टूल का नाम और
तर्क दिखाने चाहिए, हाँ का इंतज़ार करना चाहिए, और उसके बाद ही कॉल करना चाहिए। केवल सिस्टम प्रॉम्प्ट
इसे लागू नहीं करता। देखें
टूल अनुमोदन लागू करें
[में अनुमोदन संबंधी मार्गदर्शन](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
और [अपने क्लाइंट में LLM जोड़ें](../03-llm-client/README.md),
और टाइप किए गए`yes` अनुमोदन के लिए
[पाठ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

टूल सूचीबद्ध करने से वे चलते नहीं हैं। इस पाठ के उदाहरण केवल टूल सूचीबद्ध करते हैं।

## शुरू करने से पहले

आपको चाहिए:

- एक मौजूदा Foundry प्रोजेक्ट जिसमें पहले से toolbox हो। इसे बनाने के लिए, इन निर्देशों का पालन करें
  [toolbox बनाएँ और प्रबंधित करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  या [toolbox की त्वरित शुरुआत](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- प्रोजेक्ट पर **Foundry User** भूमिका
  ([की पूर्वापेक्षाएँ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [और](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  उस tenant में साइन इन किया हुआ `az login` जिसके पास प्रोजेक्ट है।
- MCP Inspector के लिए Node.js 26.14.0 LTS और Python क्लाइंट के लिए Python 3.13।

### toolbox endpoint प्राप्त करें

इसका उपयोग करें **उपभोक्ता** endpoint। इनमें से कोई एक तरीका अपनाएँ:

- VS Code में, चुनें **Foundry Toolkit** Activity Bar में। My Resources के अंतर्गत
  **अपने प्रोजेक्ट को विस्तृत करें, फिर**, Tools **चुनें।**. Toolboxes **टैब पर,**
  Endpoint URL **कॉलम में दिए मान को कॉपी करें।** या चलाएँ
- और ऊपर दिए `azd ai toolbox show <toolbox-name>` उपभोक्ता पैटर्न से URL बनाएँ।
  इसे एक environment variable में सहेजें। PowerShell में:

bash में:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

चरण 1: साइन इन करें और token प्राप्त करें

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Inspector को bearer token चाहिए। Foundry के लिए कम समय तक मान्य Entra token प्राप्त करें और

इसे environment variable में रखें। token को URL में कभी न रखें।
PowerShell:

bash:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

सावधानी: token को पासवर्ड की तरह सुरक्षित रखें। इसे प्रिंट, साझा या कमिट न करें।

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> कमांड लाइन पर टाइप किए गए token shell इतिहास या प्रक्रिया
> सूचियों में आ सकते हैं, इसलिए काम पूरा होने पर variable साफ़ करें
> देखें (संसाधन साफ़ करें
> [चरण 2: MCP Inspector से टूल सूचीबद्ध करें](#clean-up-when-you-finish)).

## pin किए गए Inspector CLI को toolbox के साथ चलाएँ। यह भेजता है

और `tools/list` नतीजा प्रिंट करता है।
PowerShell:

bash:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

नतीजे में हर टूल के साथ एक

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

, एक `name`, एक `description`और, `inputSchema`toolbox टूलों के लिए, एक
मान होता है। `_meta.tool_configuration.require_approval` जब Inspector उन्हें प्रिंट करता है, तो वह संवेदनशील headers को छिपा देता है। Inspector के अन्य
विकल्पों के लिए देखें
सर्वर का निरीक्षण और डीबग करें [चरण 3: Python से टूल सूचीबद्ध करें](../13-mcp-inspector/README.md).

## यह

स्क्रिप्ट साइन इन करने के लिए [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) का उपयोग करती है, जो आपके
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
सेशन का पुनः उपयोग करता है। यह toolbox से जुड़ती है, हर `az login` टूल को सूचीबद्ध करती है, और हर टूल का नाम, अनुमोदन सेटिंग और विवरण प्रिंट करती है। यह कभी
कोई टूल कॉल नहीं करती और token कभी प्रिंट नहीं करती।
इस

फ़ोल्डर से: `16-foundry-toolbox/python` स्क्रिप्ट पढ़ती है

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

environment से। इसके बजाय, आप कॉपी कर सकते हैं `TOOLBOX_ENDPOINT` को
`.env.example` और वहाँ endpoint पेस्ट कर सकते हैं; `.env` को `.env` Git अनदेखा करता है। यदि variable मौजूद नहीं है, तो स्क्रिप्ट साइन इन करने से पहले रुक जाती है।
स्क्रिप्ट का मूल भाग token को header के रूप में भेजता है और टूल माँगता है:

यह क्लाइंट को पुराने कनेक्शन हैंडशेक पर वापस जाने देता है, जब

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` सर्वर को इसकी ज़रूरत होती है। स्क्रिप्ट क्लाइंट द्वारा वास्तव में सहमत किए गए
प्रोटोकॉल संस्करण को प्रिंट करती है, ताकि आप देख सकें कि आपके toolbox ने किसका उपयोग किया।
उदाहरण आउटपुट

केवल उदाहरण के लिए; आपके टूल के नाम, संस्करण और विवरण (अलग होंगे
यदि):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

का उपयोग कोई एजेंट करता, तो एजेंट के कोड को कॉल करने से पहले `send_email` उपयोगकर्ता से पूछना पड़ता।
अन्य भाषाएँ

## Microsoft केवल

Python और .NET **के लिए toolbox इंटीग्रेशन का रखरखाव करता है, इसलिए इस** पाठ में TypeScript, Java या Rust के उदाहरण शामिल नहीं हैं। किसी
अन्य भाषा से toolbox कॉल करने के लिए, आपको एक सामान्य MCP Streamable HTTP क्लाइंट का उपयोग करना होगा, अपना
Entra token प्राप्त करना होगा
और होस्ट किए गए एजेंट का `https://ai.azure.com/.default`runtime contract
स्वयं लागू करना होगा
([होस्ट किए गए एजेंट के साथ toolbox का उपयोग करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
अन्य भाषाओं के नमूने तब बनाए जाने की योजना है, जब इसे कस्टम
साइन-इन कोड के बिना दिखाया जा सके।

## समस्या-निवारण

| लक्षण | क्या जाँचें |
| --- | --- |
| HTTP 401 | Token की समय-सीमा समाप्त हो गई है या उसका scope गलत है। इसके लिए नया token प्राप्त करें `https://ai.azure.com/.default`. |
| HTTP 403 | पहुँच की दो जाँचें होती हैं: आपकी पहचान toolbox को कॉल करती है, और toolbox हर डाउनस्ट्रीम टूल को कॉल करता है। पहले प्रोजेक्ट, संस्करण और अपनी भूमिका जाँचें; देखें [toolbox प्रमाणीकरण](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| कोई टूल नहीं, या अपेक्षा से कम टूल | toolbox का नाम जाँचें और देखें कि डिफ़ॉल्ट संस्करण में अपेक्षित टूल हैं या नहीं। MCP, A2A या OpenAPI टूलों के लिए उनके कनेक्शन और अनुमतियाँ जाँचें। अंतर्निहित टूल अभी भी सेटअप हो रहे हो सकते हैं; कुछ सेकंड प्रतीक्षा करें और फिर कोशिश करें। |
| नए संस्करण के टूल दिखाई नहीं देते | उपभोक्ता एंडपॉइंट केवल डिफ़ॉल्ट संस्करण उपलब्ध कराता है। [संस्करण को प्रमोट करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), या डेवलपर एंडपॉइंट से उसका परीक्षण करें। |
| कुछ और | अनुसरण करें [समस्या निवारण करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) और [खोज संबंधी विफलताओं का निदान करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)। सहायता अनुरोधों में कभी भी टोकन शामिल न करें। |

## अपनी समझ की जाँच करें

1. प्रबंधित MCP एंडपॉइंट कौन-सा है: Foundry Toolkit या Foundry Toolbox?
   *Foundry Toolbox। Foundry Toolkit, VS Code एक्सटेंशन है.*
2. किसी टूल को चिह्नित किया गया है `require_approval=always`। क्या टूलबॉक्स किसी ऐसे
   `tools/call` को अस्वीकार करेगा जिसे किसी ने मंज़ूरी नहीं दी? *नहीं। आपके एजेंट के कोड को उपयोगकर्ता से
   पहले पूछना होगा.*
3. एजेंट में उपभोक्ता एंडपॉइंट का उपयोग क्यों करें? *यह हमेशा डिफ़ॉल्ट
   संस्करण उपलब्ध कराता है, इसलिए आप एजेंट का कोड बदले बिना नए संस्करण को प्रमोट कर सकते हैं.*

## सारांश और अगला कदम

एक Foundry toolbox कई तरह के टूल को एक MCP एंडपॉइंट के पीछे उपलब्ध कराता है और Microsoft Entra ID से साइन इन
करके। आपने Inspector और Python से इसके टूल सूचीबद्ध किए
उनमें से किसी को भी चलाए बिना। याद रखें कि [सफ़ाई करें](#clean-up-when-you-finish),
फिर वापस जाएँ [लर्निंग पाथ पर](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->