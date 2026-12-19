# Foundry Toolbox के हो?

**ऐच्छिक – क्लाउड आवश्यक.** यो पाठ निःशुल्क शुरुआती सिकाइ मार्गभन्दा बाहिरको हो।

**स्तर:** मध्यम; ऐच्छिक। **अनुमानित समय:** का लागि १५ मिनेट
यदि तपाईंसँग पहिले नै toolbox छ भने अभ्यासका चरणहरू, र
पढाइसमेत गर्दा ३०–४५ मिनेट। **पूर्वसर्त:** [क्लाइन्ट सिर्जना गर्नुहोस्](../02-client/README.md),
[सर्भर निरीक्षण र डिबग गर्नुहोस्](../13-mcp-inspector/README.md)र
[Toolkit, Toolbox र bridge बीचको भिन्नता](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ऐच्छिक मार्ग:** पछि [सर्भर निरीक्षण र डिबग गर्नुहोस्](../13-mcp-inspector/README.md);
त्यसपछि फर्कनुहोस् [सिकाइ मार्गमा](../README.md#your-learning-path).

> [!WARNING]
> **Azure आवश्यक (सशुल्क स्रोतहरू).** तपाईंलाई Azure सदस्यता,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> परियोजना, toolbox र डिप्लोय गरिएको मोडेल चाहिन्छ। यी स्रोतहरू उपलब्ध रहुन्जेल पैसा लाग्न सक्छ
> । यदि तपाईं निःशुल्क शुरुआती सिकाइ मार्ग पछ्याउँदै हुनुहुन्छ भने यो पाठ छोड्नुहोस्; पाठ्यक्रमको पछिल्लो कुनै पनि सामग्री यसमा निर्भर
> छैन।

<!-- Separate callouts. -->

> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट गरिएको endpoint सम्बन्धी चेतावनी:** यो लक्ष्य यस पाठ्यक्रमको स्थानीय कोड र
टुलिङमा लागू हुन्छ, Microsoft को होस्ट गरिएको सेवामा होइन। यो पाठले होस्ट गरिएको Foundry Toolbox endpoint ले कुन MCP
संशोधन प्रयोग गर्छ भन्ने पुष्टि गर्दैन, र पाठ्यक्रमले त्यो endpoint लाई
अनुरूप छ कि छैन भनेर परीक्षण गरेको छैन `2026-07-28`. कुनै पनि `2026-07-28`
व्यवहारमा निर्भर हुनुअघि
[Foundry Toolbox कागजात](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
र तपाईंको क्लाइन्टले वास्तवमा वार्ता गरेको प्रोटोकल संस्करण जाँच्नुहोस्;
[चरण ३ को स्क्रिप्ट](#step-3-list-tools-with-python) त्यो देखाउँछ। प्रगति यहाँ ट्र्याक गर्नुहोस्
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## काम सकिएपछि सफा गर्नुहोस्

यो पाठले toolbox बाट मात्र पढ्ने भएकाले यसले कुनै स्रोत सिर्जना गर्दैन। यदि तपाईंले
यो पाठका लागि मात्र toolbox वा परियोजना सिर्जना गर्नुभएको हो भने, पछि त्यसलाई मेटाउनुहोस् ताकि त्यसका लागि
भुक्तानी गर्न बन्द होस्:

1. तपाईंको shell बाट access token हटाउनुहोस् (हेर्नुहोस् [चरण १](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell मा, वा `unset TOKEN` bash मा।
2. Azure Developer CLI प्रयोग गरेर toolbox
   [मेटाउनुहोस्](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` extension सहितको संस्करण 1.25 वा पछिल्लो `microsoft.foundry` प्रयोग गर्नुहोस्), वा यसलाई मेटाउनुहोस्
   Foundry Toolkit को Toolboxes ट्याबबाट:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   toolbox मेटाएपछि यसको endpoint ले काम गर्न छोड्छ।
3. यदि तपाईंले यो पाठका लागि मात्र resource group सिर्जना गर्नुभएको हो भने, Azure portal मा resource
   group मेटाउनुहोस्, वा परियोजना फोल्डरबाट `azd down` चलाउनुहोस्।
   यो त्यही फोल्डर हो जसले यसलाई `azd down` सिर्जना गरेको थियो। यसले resource group भित्रका सबै कुरा स्थायी रूपमा मेटाउँछ,
   त्यसैले साझा वा पहिलेबाट रहेको परियोजनामा यसलाई नचलाउनुहोस्। हेर्नुहोस्
   [स्रोतहरू सफा गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## तपाईंले के सिक्नुहुनेछ

यो पाठको अन्त्यसम्ममा, तपाईंले यी काम गर्न सक्नुहुनेछ:

- Foundry toolbox के हो र यसले कुन प्रकारका टुलहरू समूहबद्ध गर्न सक्छ भनेर व्याख्या गर्नुहोस्।
- एजेन्टहरू toolbox मा कसरी जडान हुन्छन् भनेर वर्णन गर्नुहोस्।
- Microsoft Entra ID बाट साइन इन गरी MCP Inspector
  र Python MCP क्लाइन्ट प्रयोग गरेर toolbox का टुलहरू सूचीबद्ध गर्नुहोस्।
- किन `require_approval=always` एक्लैले टुल कल रोक्दैन भनेर व्याख्या गर्नुहोस्।

## Toolkit, Toolbox र bridge फरक कुरा हुन्

**Foundry Toolkit** VS Code extension हो। **Foundry Toolbox** परियोजनाभित्रको व्यवस्थापित
MCP endpoint हो; यो पाठमा यही समेटिएको छ।
**MCP bridge** मा [पाठ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
तपाईंको आफ्नै कोडले MCP टुलहरू एजेन्टलाई दिने पाठ्यक्रमको ढाँचा हो। हेर्नुहोस्
तुलना [तालिका](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) र
शब्दावली [।](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox के हो?

एउटा [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
Foundry ले उपलब्ध गराउने टुलहरूको छानिएको समूह हो, जुन **एउटै MCP-अनुरूप
endpoint**. मार्फत पाइन्छ। तपाईंले यसलाई Foundry परियोजनामा एकपटक बनाउनुहुन्छ, त्यसपछि पहुँच भएका कुनै पनि एजेन्ट वा MCP क्लाइन्टले
यसका टुलहरू पत्ता लगाउन र प्रयोग गर्न सक्छ। प्रत्येक टुलका प्रमाणपत्रहरू एजेन्टको कोडमा नभई
परियोजनाका connections मा रहन्छन्।

toolbox मा गरिने प्रत्येक परिवर्तनले अपरिवर्तनीय **संस्करण**. पहिलो संस्करण
बन्छ `default_version`; एजेन्टहरूले देख्नुअघि पछिल्ला संस्करणहरूलाई प्रवर्द्धन गर्नुपर्छ
।

### toolbox ले समूहबद्ध गर्न सक्ने टुलका प्रकारहरू

समर्थित टुलहरूको [सूचीअनुसार](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
एउटै toolbox ले यी टुलहरू संयोजन गर्न सक्छ:

- [MCP सर्भरहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  यसमा [connector namespaces द्वारा सञ्चालित व्यवस्थापित MCP सर्भरहरू समावेश छन्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**पूर्वावलोकन**)
- [OpenAPI टुलहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [एजेन्ट-देखि-एजेन्ट (A2A) टुलहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [वेब खोज](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  स्वचालन, Fabric IQ, Work IQ र reminder टुल
- [टुल खोज](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  जसले थप्छ `tool_search` र `call_tool` ठूला toolbox का लागि सहयोगी टुलहरू
- [सीपहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**पूर्वावलोकन**)

केही एजेन्ट टुलहरू toolbox मा राख्न मिल्दैन; यसमा
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
पर्छ। प्रत्येक टुल प्रकार सबै क्षेत्रमा वा सबै मोडेलसँग उपलब्ध हुँदैन।

## toolbox एजेन्टसँग कसरी जडान हुन्छ

toolbox Streamable HTTP मार्फत पहुँच गरिने MCP सर्भर हो। कल गर्ने पक्षले
Microsoft Entra bearer token पठाउँछन्, जसको scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*पाठ्य विकल्प:* एजेन्ट वा MCP क्लाइन्टले Entra
token प्रयोग गरी एउटा toolbox endpoint मा MCP अनुरोधहरू पठाउँछ। toolbox ले परियोजनाका connections मा
भण्डारण गरिएका प्रमाणपत्रहरू प्रयोग गरेर प्रत्येक कललाई मिल्दो MCP सर्भर, OpenAPI टुल, A2A एजेन्ट वा अन्तर्निर्मित टुलमा पठाउँछ।
।

जडान गर्ने सामान्य तरिकाहरू:

- **होस्ट गरिएका एजेन्टहरू** Microsoft द्वारा अनुरक्षित
  [Python र .NET integrations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (हेर्नुहोस् [होस्ट गरिएका एजेन्टहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** मार्फत [LangChain सँग Foundry Toolbox प्रयोग गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **कुनै पनि MCP क्लाइन्ट**, जस्तै MCP Inspector वा यस
  पाठको Python क्लाइन्ट, toolbox ले कुन टुलहरू उपलब्ध गराउँछ भनेर जाँच्न।

toolbox का दुईवटा [endpoint ढाँचा हुन्छन्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| भूमिका | Endpoint | प्रयोग |
| --- | --- | --- |
| उपभोक्ता | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | एजेन्टहरू जडान गर्नुहोस्; यसले सधैँ `default_version` |
| विकासकर्ता | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | प्रवर्द्धन गर्नुअघि कुनै खास संस्करण परीक्षण गर्नुहोस् |

`{project_endpoint}` यसरी देखिन्छ
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### अनुमोदनको जिम्मेवारी तपाईंको एजेन्टको हो

toolbox ले कुनै टुललाई `require_approval=always`भनी चिन्ह लगाउन सक्छ। तर endpoint **ले
त्यो टुलको कललाई रोक्दैन** `tools/call` : कसैले नसोधे पनि एजेन्टले त्यसलाई कल गर्न सक्छ। तपाईंको एजेन्टको आफ्नै कोडले टुलको नाम र
तर्कहरू प्रयोगकर्तालाई देखाउनुपर्छ, स्वीकृतिका लागि पर्खनुपर्छ, त्यसपछि मात्र कल गर्नुपर्छ।
system prompt ले मात्र यो कुरा लागू गराउँदैन। हेर्नुहोस्
।
[टुल अनुमोदन लागू गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
मा रहेको अनुमोदनसम्बन्धी निर्देशन [तपाईंको क्लाइन्टमा LLM थप्नुहोस्](../03-llm-client/README.md),
र typed-`yes` अनुमोदन
[पाठ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

टुलहरू सूचीबद्ध गर्दा तिनलाई चलाइँदैन। यो पाठका उदाहरणहरूले टुलहरू मात्र सूचीबद्ध गर्छन्।

## सुरु गर्नुअघि

तपाईंलाई यी चाहिन्छ:

- पहिल्यै toolbox भएको Foundry परियोजना। toolbox सिर्जना गर्न
  [toolbox सिर्जना र व्यवस्थापन गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  वा [toolbox को द्रुत सुरुआत](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- पछ्याउनुहोस्। परियोजनामा **Foundry User** भूमिका
  ([पूर्वसर्तहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- । [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  मा साइन इन गरिएको `az login` हुनुपर्छ, जुन परियोजनाको स्वामित्व भएको tenant मा हो।
- MCP Inspector का लागि Node.js 26.14.0 LTS र Python क्लाइन्टका लागि Python 3.13।

### toolbox endpoint प्राप्त गर्नुहोस्

उपभोक्ता **endpoint** प्रयोग गर्नुहोस्। यीमध्ये कुनै एक गर्नुहोस्:

- VS Code मा, **Foundry Toolkit** Activity Bar बाट चयन गर्नुहोस्। My Resources अन्तर्गत
  **आफ्नो परियोजना**, विस्तार गर्नुहोस्, त्यसपछि **Tools**. चयन गर्नुहोस्। **Toolboxes**
  ट्याबमा, **Endpoint URL** स्तम्भको मान प्रतिलिपि गर्नुहोस्।
- वा चलाउनुहोस् `azd ai toolbox show <toolbox-name>` र माथिको उपभोक्ता ढाँचाबाट URL बनाउनुहोस्
  ।

यसलाई environment variable मा राख्नुहोस्। PowerShell मा:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash मा:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## चरण १: साइन इन गरी token प्राप्त गर्नुहोस्

Inspector लाई bearer token चाहिन्छ। Foundry का लागि छोटो समयसम्म मान्य Entra token प्राप्त गरी
environment variable मा राख्नुहोस्। URL मा token कहिल्यै नराख्नुहोस्।

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> token लाई पासवर्डसरह सुरक्षित राख्नुहोस्। यसलाई नछाप्नुहोस्, साझा नगर्नुहोस् वा commit नगर्नुहोस्।
> कमाण्ड लाइनमा टाइप गरिएका token shell history वा process
> सूचीमा पर्न सक्छन्, त्यसैले काम सकिएपछि variable हटाउनुहोस् (हेर्नुहोस्
> [सफा गर्नुहोस्](#clean-up-when-you-finish)).

## चरण २: MCP Inspector प्रयोग गरी टुलहरू सूचीबद्ध गर्नुहोस्

toolbox विरुद्ध निश्चित संस्करणको Inspector CLI चलाउनुहोस्। यसले `tools/list` पठाउँछ र
नतिजा देखाउँछ।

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

नतिजामा प्रत्येक टुलसँग `name`एउटा `description`एउटा `inputSchema`र
toolbox टुलहरूका लागि `_meta.tool_configuration.require_approval` मान हुन्छ।
Inspector ले देखाउँदा संवेदनशील header हरू लुकाउँछ। Inspector का थप
विकल्पहरूका लागि हेर्नुहोस् [सर्भर निरीक्षण र डिबग गर्नुहोस्](../13-mcp-inspector/README.md).

## चरण ३: Python प्रयोग गरी टुलहरू सूचीबद्ध गर्नुहोस्

यो [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) स्क्रिप्टले साइन इन गर्न
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
प्रयोग गर्छ, जसले तपाईंको `az login` सत्र पुनःप्रयोग गर्छ। यसले toolbox मा जडान गरी हरेक टुल सूचीबद्ध गर्छ
र प्रत्येक टुलको नाम, अनुमोदन सेटिङ र विवरण देखाउँछ। यसले कुनै टुल
कल गर्दैन र token पनि देखाउँदैन।

यस `16-foundry-toolbox/python` फोल्डरबाट:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

स्क्रिप्टले वातावरणबाट `TOOLBOX_ENDPOINT` पढ्छ। यसको सट्टा प्रतिलिपि गरेर
`.env.example` मा राख्न `.env` र त्यहाँ endpoint टाँस्न सक्नुहुन्छ; `.env` यसलाई
Git ले बेवास्ता गर्छ। variable नभएमा स्क्रिप्टले साइन इन गर्नुअघि नै रोकिन्छ।

स्क्रिप्टको मुख्य भागले token लाई header का रूपमा पठाएर टुलहरू माग्छ:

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

`mode="auto"` सर्भरलाई आवश्यक परे क्लाइन्टलाई पुरानो जडान प्रक्रिया प्रयोग गर्न दिन्छ।
स्क्रिप्टले क्लाइन्टले वास्तवमा वार्ता गरेको प्रोटोकल संस्करण देखाउँछ,
त्यसैले तपाईंले आफ्नो toolbox ले कुन संस्करण प्रयोग गर्‍यो भनेर देख्न सक्नुहुन्छ।

उदाहरण नतिजा (केवल उदाहरणका लागि; तपाईंका टुलका नाम, संस्करण र विवरणहरू
फरक हुनेछन्):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

यदि `send_email` एजेन्टले प्रयोग गरेको भए, एजेन्टको कोडले टुल कल गर्नुअघि
प्रयोगकर्तासँग सोध्नुपर्ने हुन्थ्यो।

## अन्य भाषाहरू

Microsoft ले toolbox integrations **Python र .NET का लागि मात्र** अनुरक्षण गर्छ, त्यसैले यस
पाठमा TypeScript, Java वा Rust का नमुना समावेश छैनन्। अर्को भाषाबाट toolbox कल गर्न
साधारण MCP Streamable HTTP क्लाइन्ट प्रयोग गर्नुपर्नेछ, आफ्नै
Entra token प्राप्त गर्नुपर्नेछ `https://ai.azure.com/.default`र होस्ट गरिएको एजेन्टको
runtime contract आफैँ कार्यान्वयन गर्नुपर्नेछ
([होस्ट गरिएको एजेन्टसँग toolbox प्रयोग गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
अन्य भाषाका नमुना आफू अनुकूल साइन-इन कोडबिना देखाउन सकिने भएपछि
योजना गरिएको छ।

## समस्या समाधान

| लक्षण | के जाँच्ने |
| --- | --- |
| HTTP 401 | token को म्याद सकिएको छ वा गलत scope प्रयोग गरिएको छ। नयाँ token प्राप्त गर्नुहोस् `https://ai.azure.com/.default`. |
| HTTP 403 | पहुँचका दुईवटा जाँच हुन्छन्: toolbox कल गर्ने तपाईंको पहिचान र toolbox ले प्रत्येक downstream टुल कल गर्दा गर्ने जाँच। पहिले परियोजना, संस्करण र आफ्नो भूमिका जाँच्नुहोस्; हेर्नुहोस् [Toolbox प्रमाणीकरण](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| कुनै टुल छैन वा अपेक्षाभन्दा कम छन् | toolbox को नाम र default संस्करणमा अपेक्षित टुलहरू छन् कि छैनन् जाँच्नुहोस्। MCP, A2A वा OpenAPI टुलका लागि तिनका connections र अनुमतिहरू जाँच्नुहोस्। अन्तर्निर्मित टुलहरू तयार हुँदै हुन सक्छन्; केही सेकेन्ड पर्खेर फेरि प्रयास गर्नुहोस्। |
| नयाँ संस्करणका उपकरणहरू देखिँदैनन् | उपभोक्ता endpoint ले पूर्वनिर्धारित संस्करण मात्र उपलब्ध गराउँछ। [संस्करणलाई प्रवर्द्धन गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), वा developer endpoint प्रयोग गरेर परीक्षण गर्नुहोस्। |
| अरू केही | अनुसरण गर्नुहोस् [समस्या निवारण गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) र [खोजसम्बन्धी विफलताहरूको निदान गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)। समर्थन अनुरोधहरूमा टोकनहरू कहिल्यै समावेश नगर्नुहोस्। |

## आफ्नो बुझाइ जाँच्नुहोस्

1. व्यवस्थित MCP endpoint कुन हो: Foundry Toolkit कि Foundry Toolbox?
   *Foundry Toolbox। Foundry Toolkit भनेको VS Code extension हो.*
2. एउटा उपकरणलाई `require_approval=always`भनेर चिनाइएको छ। के toolbox ले यस्तो
   `tools/call` कसैले पनि स्वीकृत नगरेको *होइन। तपाईंको एजेन्टको कोडले प्रयोगकर्तालाई पहिले
   सोध्नुपर्छ.*
3. एजेन्टहरूमा उपभोक्ता endpoint किन प्रयोग गर्ने? *यसले सधैँ पूर्वनिर्धारित
   संस्करण उपलब्ध गराउँछ, त्यसैले एजेन्टको कोड नबदली नयाँ संस्करण प्रवर्द्धन गर्न सक्नुहुन्छ.*

## सारांश र अर्को चरण

Foundry toolbox ले Microsoft Entra ID बाट साइन इन गरी विभिन्न प्रकारका धेरै उपकरणहरूलाई एउटै MCP endpoint पछाडि राख्छ। तपाईंले Inspector र Python प्रयोग गरेर यसका उपकरणहरू सूचीबद्ध गर्नुभयो
तीमध्ये कुनै पनि नचलाइकन। याद गर्नुहोस्,
सफा गर्नुहोस् [सफाइ गर्नुहोस्](#clean-up-when-you-finish),
त्यसपछि फर्कनुहोस् [सिकाइ मार्गमा](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->