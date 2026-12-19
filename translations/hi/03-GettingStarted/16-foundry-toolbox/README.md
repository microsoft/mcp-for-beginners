# Foundry Toolbox क्या है?

**वैकल्पिक – क्लाउड आवश्यक.** यह पाठ निःशुल्क शुरुआती ट्रैक के बाहर है।

**स्तर:** मध्यवर्ती; वैकल्पिक। **अनुमानित समय:** के लिए 15 मिनट
यदि आपके पास पहले से टूलबॉक्स है तो व्यावहारिक चरणों के लिए, और
पढ़ने सहित 30–45 मिनट। **पूर्वापेक्षा:** [क्लाइंट बनाएं](../02-client/README.md),
[सर्वर का निरीक्षण और डीबग करें](../13-mcp-inspector/README.md)और
[Toolkit बनाम Toolbox बनाम bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**वैकल्पिक पथ:** के बाद [सर्वर का निरीक्षण और डीबग करें](../13-mcp-inspector/README.md);
फिर वापस जाएं [सीखने के पथ पर](../README.md#your-learning-path).

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधन).** आपको Azure subscription, एक
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project जिसमें toolbox हो, और एक deployed model चाहिए। ये संसाधन मौजूद रहने तक पैसे खर्च हो सकते हैं
> यदि आप निःशुल्क शुरुआती ट्रैक का अनुसरण कर रहे हैं, तो यह पाठ छोड़ दें;
> पाठ्यक्रम में आगे की कोई चीज़ इस पर निर्भर नहीं करती।

<!-- Separate callouts. -->

> यह पाठ लक्षित है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट किए गए endpoint के बारे में सावधानी:** यह लक्ष्य इस पाठ्यक्रम के स्थानीय कोड और
tooling पर लागू होता है, Microsoft की होस्ट की गई सेवा पर नहीं। यह पाठ यह प्रमाणित नहीं करता कि होस्ट किया गया MCP
Foundry Toolbox endpoint MCP का कौन-सा संशोधन बोलता है, और पाठ्यक्रम ने उस endpoint का
के विरुद्ध परीक्षण नहीं किया है `2026-07-28`। किसी भी `2026-07-28`
व्यवहार पर निर्भर होने से पहले,
[Foundry Toolbox दस्तावेज़](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
और आपके क्लाइंट द्वारा वास्तव में बातचीत में तय किए गए protocol version की जाँच करें;
[Step 3 script](#step-3-list-tools-with-python) इसे दिखाती है। प्रगति यहाँ ट्रैक करें
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## काम पूरा होने पर संसाधन साफ़ करें

यह पाठ केवल toolbox से जानकारी पढ़ता है, इसलिए यह कोई संसाधन नहीं बनाता। यदि आपने
सिर्फ़ इस पाठ के लिए toolbox या project बनाया है, तो बाद में उसे हटा दें ताकि
उसके लिए भुगतान बंद हो जाए:

1. अपने shell से access token साफ़ करें (देखें [Step 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell में, या `unset TOKEN` bash में।
2. इसका उपयोग करके toolbox हटाएँ
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` संस्करण 1.25 या बाद के संस्करण में `microsoft.foundry` extension), या इसे हटाएँ
   Foundry Toolkit में Toolboxes टैब से:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Toolbox हटाने के बाद उसका endpoint काम करना बंद कर देता है।
3. यदि आपने केवल इस पाठ के लिए resource group बनाया है, तो Azure portal में
   resource group हटाएँ, या चलाएँ `azd down` उस project folder से जिसने
   इसे बनाया था। `azd down` यह उस resource group की हर चीज़ को स्थायी रूप से हटा देता है,
   इसलिए इसे किसी साझा या मौजूदा project पर न चलाएँ। देखें
   [संसाधन साफ़ करें](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## आप क्या सीखेंगे

इस पाठ के अंत तक, आप ये कर सकेंगे:

- समझाएँ कि Foundry toolbox क्या है और यह किस प्रकार के tools को एक साथ समूहित कर सकता है।
- वर्णन करें कि agents toolbox से कैसे जुड़ते हैं।
- Microsoft Entra ID से साइन इन करें और MCP Inspector के साथ toolbox के tools सूचीबद्ध करें
  और Python MCP client के साथ।
- समझाएँ कि `require_approval=always` अपने आप किसी tool call को क्यों नहीं रोकता।

## Toolkit, Toolbox और bridge अलग-अलग चीज़ें हैं

**Foundry Toolkit** एक VS Code extension है। **Foundry Toolbox** एक प्रबंधित
Foundry project में MCP endpoint है; इसी के बारे में यह पाठ है।
**MCP bridge** में [पाठ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
पाठ्यक्रम का एक तरीका है जिसमें आपका अपना कोड MCP tools को agent तक पहुँचाता है। देखें
देखें [तुलना तालिका](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) और
शब्दावली [।](../../00-Introduction/glossary.md#foundry-toolbox).

## Toolbox क्या है?

एक [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
tools का चुना हुआ समूह है, जिसे Foundry एक **MCP-संगत
endpoint**. के ज़रिए उपलब्ध कराता है। इसे Foundry project में एक बार बनाएं, और पहुँच रखने वाला कोई भी agent या MCP client
इसके tools खोज और उपयोग कर सकता है। प्रत्येक tool के credentials
project connections में रहते हैं, आपके agent के कोड में नहीं।

Toolbox में हर बदलाव एक अपरिवर्तनीय **संस्करण**. बनाता है। पहला संस्करण
बन जाता है `default_version`; agents द्वारा देखे जाने से पहले बाद के संस्करणों को promote करना होगा
।

### Toolbox में समूहित किए जा सकने वाले tool प्रकार

के अनुसार [समर्थित tools की सूची](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
एक toolbox में ये शामिल हो सकते हैं:

- [MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  जिनमें शामिल हैं [connector namespaces से संचालित प्रबंधित MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**पूर्वावलोकन**)
- [OpenAPI tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-to-agent (A2A) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  automation, Fabric IQ, Work IQ और reminder tool
- [Tool search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  जो जोड़ता है `tool_search` और `call_tool` बड़े toolboxes के लिए सहायक सुविधाएँ
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**पूर्वावलोकन**)

कुछ agent tools को toolbox में शामिल नहीं किया जा सकता, जिनमें शामिल है
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
हर क्षेत्र या हर model के साथ सभी tool प्रकार उपलब्ध नहीं होते।

## Toolbox agents से कैसे जुड़ता है

Toolbox एक MCP server है, जिस तक Streamable HTTP के ज़रिए पहुँचा जाता है। कॉल करने वाले
scope के लिए Microsoft Entra bearer token भेजते हैं `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*पाठ्य रूपांतरण:* एक agent या MCP client Entra token के साथ MCP requests को
एक toolbox endpoint पर भेजता है। Toolbox प्रत्येक call को संबंधित
MCP server, OpenAPI tool, A2A agent या built-in tool तक पहुँचाता है और
project के connections में संग्रहित credentials का उपयोग करता है।

जुड़ने के सामान्य तरीके:

- **होस्ट किए गए agents** Microsoft द्वारा अनुरक्षित
  [Python और .NET integrations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (देखें [होस्ट किए गए agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** के साथ [Foundry Toolbox को LangChain के साथ उपयोग करें](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **कोई भी MCP client**, जैसे MCP Inspector या इस पाठ में दिया गया Python client,
  यह जाँचने के लिए कि toolbox कौन-से tools उपलब्ध कराता है।

Toolbox के दो [endpoint पैटर्न होते हैं](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| भूमिका | Endpoint | इसका उपयोग करें |
| --- | --- | --- |
| उपभोक्ता | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | agents को जोड़ें; यह हमेशा `default_version` |
| डेवलपर | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | किसी विशिष्ट संस्करण को promote करने से पहले जाँचें |

`{project_endpoint}` का रूप ऐसा होता है
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### अनुमोदन की ज़िम्मेदारी आपके agent की है

Toolbox किसी tool को चिह्नित कर सकता है `require_approval=always`। Endpoint **नहीं
रोकता** `tools/call` उस tool के लिए: agent फिर भी किसी से पूछे बिना उसे call कर सकता है।
आपके agent के अपने कोड को उपयोगकर्ता को tool का नाम और
arguments दिखाने चाहिए, अनुमति की प्रतीक्षा करनी चाहिए, और उसके बाद ही call करना चाहिए। केवल system prompt
इसका पालन लागू नहीं करता। देखें
[Tool approval लागू करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
अनुमोदन संबंधी मार्गदर्शन [अपने client में LLM जोड़ें](../03-llm-client/README.md),
और typed-`yes` अनुमोदन, पाठ
[5.13 में](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Tools सूचीबद्ध करने से वे चलते नहीं हैं। इस पाठ के उदाहरण केवल tools सूचीबद्ध करते हैं।

## शुरू करने से पहले

आपको चाहिए:

- एक मौजूदा Foundry project जिसमें पहले से toolbox हो। एक बनाने के लिए, इन निर्देशों का पालन करें
  [Toolbox बनाएं और प्रबंधित करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  या [toolbox quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- project पर **Foundry User** भूमिका
  ([पूर्वापेक्षाएँ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  से साइन इन किया हुआ `az login` उस tenant में जिसके पास project है।
- MCP Inspector के लिए Node.js 26.14.0 LTS, और Python client के लिए Python 3.13।

### Toolbox endpoint प्राप्त करें

उपयोग करें **उपभोक्ता** endpoint। इनमें से कोई एक तरीका अपनाएँ:

- VS Code में, चुनें **Foundry Toolkit** Activity Bar में। My Resources के अंतर्गत
  **अपने project को**, विस्तृत करें, फिर **Tools**. Toolboxes **टैब पर**
  Endpoint URL **कॉलम में मौजूद मान कॉपी करें।** या चलाएँ
- और ऊपर दिए गए `azd ai toolbox show <toolbox-name>` consumer pattern से URL बनाएं।
  इसे environment variable में रखें। PowerShell में:

bash में:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Step 1: साइन इन करें और token प्राप्त करें

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Inspector को bearer token चाहिए। Foundry के लिए कम समय तक मान्य Entra token लें और

उसे environment variable में रखें। URL में कभी भी token न डालें।
PowerShell:

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Token को पासवर्ड की तरह सुरक्षित रखें। इसे प्रिंट, साझा या commit न करें।
> कमांड लाइन पर टाइप किए गए tokens shell history या process
> सूचियों में रह सकते हैं, इसलिए काम पूरा होने पर variable साफ़ करें (देखें
> [साफ़ करें](#clean-up-when-you-finish)).

## Step 2: MCP Inspector से tools सूचीबद्ध करें

पिन किए गए Inspector CLI को toolbox पर चलाएँ। यह भेजता है `tools/list` और
परिणाम प्रिंट करता है।

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

परिणाम में प्रत्येक tool के साथ `name`एक `description`एक `inputSchema`और,
toolbox tools के लिए, एक `_meta.tool_configuration.require_approval` मान होता है।
Inspector प्रिंट करते समय संवेदनशील headers को छिपा देता है। Inspector के अन्य
विकल्पों के लिए देखें [सर्वर का निरीक्षण और डीबग करें](../13-mcp-inspector/README.md).

## Step 3: Python से tools सूचीबद्ध करें

यह [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script साइन इन करता है
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
जो आपका `az login` session दोबारा इस्तेमाल करता है। यह toolbox से जुड़ता है, हर
tool को सूचीबद्ध करता है और प्रत्येक tool का नाम, approval setting और विवरण प्रिंट करता है। यह कभी भी
किसी tool को call नहीं करता और token प्रिंट नहीं करता।

इस `16-foundry-toolbox/python` folder से:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

यह script पढ़ता है `TOOLBOX_ENDPOINT` environment से। इसके बजाय आप कॉपी कर सकते हैं
`.env.example` में `.env` और वहाँ endpoint पेस्ट कर सकते हैं; `.env` को
Git अनदेखा करता है। यदि variable मौजूद नहीं है, तो script साइन इन करने से पहले रुक जाता है।

Script का मुख्य हिस्सा token को header के रूप में भेजता है और tools माँगता है:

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

`mode="auto"` क्लाइंट को पुराने connection handshake पर वापस जाने देता है, जब
किसी server को इसकी ज़रूरत हो। Script वह protocol version प्रिंट करता है जिस पर क्लाइंट ने वास्तव में
बातचीत में सहमति बनाई, ताकि आप देख सकें कि आपके toolbox ने कौन-सा संस्करण इस्तेमाल किया।

उदाहरण आउटपुट (केवल उदाहरण के लिए; आपके tool नाम, संस्करण और विवरण
अलग होंगे):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

यदि `send_email` का उपयोग किसी agent द्वारा किया जाता, तो agent के कोड को
call करने से पहले उपयोगकर्ता से पूछना पड़ता।

## अन्य भाषाएँ

Microsoft केवल **Python और .NET** के लिए toolbox integrations अनुरक्षित करता है, इसलिए इस
पाठ में TypeScript, Java या Rust के नमूने शामिल नहीं हैं। किसी अन्य भाषा से toolbox को call करने के लिए,
आप एक सामान्य MCP Streamable HTTP client का उपयोग करेंगे, अपना
Entra token `https://ai.azure.com/.default`के लिए प्राप्त करेंगे, और होस्ट किए गए agent का
runtime contract स्वयं लागू करेंगे
([होस्ट किए गए agent के साथ toolbox का उपयोग करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
अन्य भाषाओं के नमूनों की योजना तब है जब इसे
custom sign-in code के बिना दिखाया जा सके।

## समस्या निवारण

| लक्षण | क्या जाँचें |
| --- | --- |
| HTTP 401 | Token की समय-सीमा समाप्त हो गई है या गलत scope का उपयोग हुआ है। इसके लिए नया token लें `https://ai.azure.com/.default`. |
| HTTP 403 | दो पहुँच जाँचें होती हैं: आपकी पहचान toolbox को call करती है, और toolbox प्रत्येक downstream tool को call करता है। पहले project, version और अपनी भूमिका जाँचें; देखें [Toolbox authentication](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| कोई tools नहीं, या अपेक्षा से कम tools | जाँचें कि toolbox का नाम सही है और default version में tools मौजूद हैं। MCP, A2A या OpenAPI tools के लिए उनके connections और permissions जाँचें। Built-in tools तैयार होने में अभी प्रक्रिया चल रही हो सकती है; कुछ सेकंड प्रतीक्षा करें और फिर कोशिश करें। |
| नए संस्करण के टूल दिखाई नहीं देते | consumer endpoint केवल डिफ़ॉल्ट संस्करण उपलब्ध कराता है। [संस्करण को प्रमोट करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), या developer endpoint से इसका परीक्षण करें। |
| कुछ और | अनुसरण करें [समस्या निवारण करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) और [खोज विफलताओं का निदान करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). सहायता अनुरोधों में कभी भी tokens शामिल न करें। |

## अपनी समझ की जाँच करें

1. प्रबंधित MCP endpoint कौन-सा है: Foundry Toolkit या Foundry Toolbox?
   *Foundry Toolbox। Foundry Toolkit VS Code एक्सटेंशन है.*
2. एक टूल को चिह्नित किया गया है `require_approval=always`. क्या toolbox किसी ऐसे
   `tools/call` टूल को अस्वीकार करेगा जिसे किसी ने मंज़ूरी नहीं दी? *नहीं। आपके एजेंट के कोड को उपयोगकर्ता से
   पहले.*
3. एजेंटों में consumer endpoint का उपयोग क्यों करें? *यह हमेशा डिफ़ॉल्ट
   संस्करण उपलब्ध कराता है, इसलिए आप एजेंट के कोड में बदलाव किए बिना नया संस्करण प्रमोट कर सकते हैं.*

## सारांश और अगला कदम

एक Foundry toolbox कई प्रकार के टूल को एक MCP endpoint के पीछे उपलब्ध कराता है, जिसमें साइन इन किया गया है
Microsoft Entra ID से। आपने Inspector और Python का उपयोग करके इसके टूल सूचीबद्ध किए
उनमें से किसी को भी चलाए बिना। याद रखें कि [सफ़ाई करें](#clean-up-when-you-finish),
फिर वापस जाएँ [सीखने के पथ पर](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->