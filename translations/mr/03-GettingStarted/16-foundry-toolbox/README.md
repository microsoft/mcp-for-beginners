# Foundry Toolbox म्हणजे काय?

**ऐच्छिक – क्लाउड आवश्यक.** हा धडा मोफत नवशिक्या अभ्यासक्रमाच्या बाहेर आहे.

**स्तर:** मध्यम; ऐच्छिक. **नियोजनाचा अंदाज:** यासाठी १५ मिनिटे
तुमच्याकडे आधीपासून टूलबॉक्स असल्यास प्रत्यक्ष सरावाच्या पायऱ्यांसाठी, आणि
वाचनासह ३०–४५ मिनिटे. **पूर्वअट:** [क्लायंट तयार करा](../02-client/README.md),
[सर्व्हरची तपासणी आणि डीबग करा](../13-mcp-inspector/README.md), आणि
[Toolkit विरुद्ध Toolbox विरुद्ध bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ऐच्छिक मार्ग:** नंतर [सर्व्हरची तपासणी आणि डीबग करा](../13-mcp-inspector/README.md);
त्यानंतर परत या [अभ्यासमार्गावर](../README.md#your-learning-path).

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधने).** तुम्हाला Azure सदस्यता, एक
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> टूलबॉक्स असलेला प्रकल्प आणि तैनात केलेले मॉडेल आवश्यक आहे. ही संसाधने उपलब्ध असताना त्यांचा खर्च होऊ शकतो
> तुम्ही मोफत नवशिक्या अभ्यासक्रमाचे अनुसरण करत असल्यास हा धडा वगळा;
> पुढील अभ्यासक्रमातील कोणतीही गोष्ट यावर अवलंबून नाही.

<!-- Separate callouts. -->

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट केलेल्या एंडपॉइंटबाबत सूचना:** हे लक्ष्य या अभ्यासक्रमाच्या स्थानिक कोड आणि
टूलिंगला लागू होते, Microsoft च्या होस्ट केलेल्या सेवेला नाही. होस्ट केलेला Foundry Toolbox एंडपॉइंट MCP ची कोणती आवृत्ती वापरतो याची हा धडा खात्री देत नाही, तसेच अभ्यासक्रमाने
त्या एंडपॉइंटची या आवृत्तीशी चाचणी केलेली नाही
तुम्ही कोणत्याही `2026-07-28`वर अवलंबून राहण्यापूर्वी `2026-07-28`
वर्तनाची,
[Foundry Toolbox दस्तऐवज](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
आणि तुमचा क्लायंट प्रत्यक्षात कोणत्या प्रोटोकॉल आवृत्तीशी वाटाघाटी करतो ते तपासा;
[Step 3 स्क्रिप्ट](#step-3-list-tools-with-python) ते दाखवते. प्रगती येथे नोंदवा
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## पूर्ण झाल्यावर साफसफाई करा

हा धडा फक्त टूलबॉक्समधून माहिती वाचतो, त्यामुळे तो संसाधने तयार करत नाही. तुम्ही
या धड्यासाठी टूलबॉक्स किंवा प्रकल्प तयार केला असल्यास, नंतर तो हटवा, म्हणजे
त्यासाठी पैसे देणे थांबेल:

1. तुमच्या शेलमधून प्रवेश टोकन काढा (पहा [Step 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell मध्ये, किंवा `unset TOKEN` bash मध्ये.
2. टूलबॉक्स हटवण्यासाठी वापरा
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` १.२५ किंवा नंतरची आवृत्ती आणि `microsoft.foundry` एक्स्टेंशन), किंवा ते हटवा
   Foundry Toolkit मधील Toolboxes टॅबमधून:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   टूलबॉक्स हटवल्यावर त्याचा एंडपॉइंट काम करणे थांबवतो.
3. तुम्ही फक्त या धड्यासाठी संसाधन गट तयार केला असल्यास, Azure पोर्टलमध्ये तो
   गट हटवा, किंवा प्रकल्प फोल्डरमधून ही कमांड चालवा `azd down` ज्याने तो
   तयार केला. `azd down` यामुळे त्या संसाधन गटातील सर्व काही कायमचे हटते,
   म्हणून सामायिक किंवा विद्यमान प्रकल्पावर ही कमांड चालवू नका. पहा
   [संसाधनांची साफसफाई करा](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## तुम्ही काय शिकाल

हा धडा पूर्ण केल्यावर, तुम्ही हे करू शकाल:

- Foundry toolbox म्हणजे काय आणि त्यात कोणत्या प्रकारची साधने एकत्र ठेवता येतात हे स्पष्ट करणे.
- एजंट टूलबॉक्सशी कसे जोडले जातात याचे वर्णन करणे.
- Microsoft Entra ID वापरून साइन इन करणे आणि MCP Inspector व
  Python MCP क्लायंटद्वारे टूलबॉक्समधील साधनांची यादी मिळवणे.
- का `require_approval=always` स्वतःहून टूल कॉल थांबवत नाही हे स्पष्ट करणे.

## Toolkit, Toolbox आणि bridge या वेगवेगळ्या गोष्टी आहेत

**Foundry Toolkit** हे VS Code एक्स्टेंशन आहे. **Foundry Toolbox** हे व्यवस्थापित
Foundry प्रकल्पातील MCP एंडपॉइंट आहे; या धड्यात याचाच समावेश आहे.
**MCP bridge** मध्ये [धडा 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
हा अभ्यासक्रमातील नमुना आहे, ज्यात तुमचा स्वतःचा कोड MCP साधने एजंटला देतो. पहा
ही [तुलना सारणी](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) आणि
हा [शब्दकोश](../../00-Introduction/glossary.md#foundry-toolbox).

## टूलबॉक्स म्हणजे काय?

एक [टूलबॉक्स](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
म्हणजे Foundry ज्या साधनांचा निवडक संच **एका MCP-सुसंगत
एंडपॉइंटद्वारे**. उपलब्ध करून देतो तो. तुम्ही तो Foundry प्रकल्पात एकदा तयार करता आणि प्रवेश असलेला कोणताही एजंट किंवा MCP क्लायंट
त्यातील साधने शोधू आणि वापरू शकतो. प्रत्येक साधनाची क्रेडेन्शियल्स
तुमच्या एजंटच्या कोडमध्ये नव्हे, तर प्रकल्पाच्या कनेक्शनमध्ये असतात.

टूलबॉक्समधील प्रत्येक बदलामुळे एक अपरिवर्तनीय **आवृत्ती तयार होते**. पहिली आवृत्ती
बनते `default_version`; एजंटना दिसण्यापूर्वी नंतरच्या आवृत्त्यांना पदोन्नत करावे लागते
त्या.

### टूलबॉक्समध्ये एकत्र ठेवता येणारे साधनांचे प्रकार

यामध्ये दिलेल्या [समर्थित साधनांच्या यादीप्रमाणे](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
एका टूलबॉक्समध्ये हे एकत्र करता येते:

- [MCP सर्व्हर](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  यामध्ये [कनेक्टर नेमस्पेसद्वारे समर्थित व्यवस्थापित MCP सर्व्हरचा समावेश आहे](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**पूर्वावलोकन**)
- [OpenAPI साधने](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [एजंट-ते-एजंट (A2A) साधने](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [वेब शोध](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), कोड इंटरप्रिटर, फाइल शोध, ब्राउझर
  स्वयंचलन, Fabric IQ, Work IQ आणि रिमाइंडर साधन
- [साधन शोध](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  जे जोडते `tool_search` आणि `call_tool` मोठ्या टूलबॉक्ससाठी सहाय्यक साधने
- [कौशल्ये](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**पूर्वावलोकन**)

काही एजंट साधने टूलबॉक्समध्ये ठेवता येत नाहीत; त्यात
[फंक्शन कॉलिंग](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
प्रत्येक प्रदेशात किंवा प्रत्येक मॉडेलसह प्रत्येक प्रकारचे साधन उपलब्ध असेलच असे नाही.

## टूलबॉक्स एजंटशी कसा जोडला जातो

टूलबॉक्स हा Streamable HTTP द्वारे जोडला जाणारा MCP सर्व्हर आहे. कॉलर
Microsoft Entra bearer token पाठवतात, ज्याची व्याप्ती `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*मजकूर पर्याय:* एजंट किंवा MCP क्लायंट Entra टोकन वापरून एका टूलबॉक्स एंडपॉइंटवर MCP विनंत्या पाठवतो. टूलबॉक्स प्रत्येक कॉल संबंधित
MCP सर्व्हर, OpenAPI साधन, A2A एजंट किंवा अंगभूत साधनाकडे पाठवतो; यासाठी
प्रकल्पाच्या कनेक्शनमध्ये साठवलेल्या क्रेडेन्शियल्सचा वापर केला जातो.
प्रकल्पाच्या कनेक्शनमध्ये साठवलेल्या क्रेडेन्शियल्सचा वापर करून.

जोडण्याचे सामान्य मार्ग:

- **होस्ट केलेले एजंट** Microsoft-देखभाल केलेल्या
  [Python आणि .NET इंटिग्रेशन्ससह](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (पहा [होस्ट केलेले एजंट](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** यासह [Foundry Toolbox चा LangChain सोबत वापर](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **कोणताही MCP क्लायंट**, उदाहरणार्थ MCP Inspector किंवा या धड्यातील Python क्लायंट,
  टूलबॉक्स कोणती साधने उपलब्ध करतो हे तपासण्यासाठी.

टूलबॉक्सचे दोन [एंडपॉइंट नमुने आहेत](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| भूमिका | एंडपॉइंट | वापर |
| --- | --- | --- |
| ग्राहक | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | एजंट जोडण्यासाठी; नेहमी ही आवृत्ती उपलब्ध करून देतो `default_version` |
| विकसक | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | पदोन्नती देण्यापूर्वी विशिष्ट आवृत्तीची चाचणी घेण्यासाठी |

`{project_endpoint}` असा दिसतो
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### मंजुरीची जबाबदारी तुमच्या एजंटची आहे

टूलबॉक्स एखादे साधन `require_approval=always`असे चिन्हांकित करू शकतो. एंडपॉइंट **त्या साधनासाठी कॉल
अडवत** `tools/call` नाही: कोणालाही विचारले न जाता एजंट तरीही ते साधन कॉल करू शकतो.
तुमच्या एजंटच्या स्वतःच्या कोडने वापरकर्त्याला साधनाचे नाव आणि
युक्तिवाद दाखवून, होकाराची वाट पाहिली पाहिजे आणि त्यानंतरच कॉल केला पाहिजे. केवळ सिस्टम प्रॉम्प्टने
हे लागू होत नाही. पहा
[साधन मंजुरी लागू करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
मधील मंजुरीविषयक मार्गदर्शन [तुमच्या क्लायंटमध्ये LLM जोडा](../03-llm-client/README.md),
आणि प्रकारित`yes` मंजुरी
[धडा 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

साधनांची यादी केल्याने ती चालत नाहीत. या धड्यातील उदाहरणे फक्त साधनांची यादी करतात.

## सुरुवात करण्यापूर्वी

तुम्हाला यांची आवश्यकता आहे:

- आधीपासून टूलबॉक्स असलेला विद्यमान Foundry प्रकल्प. टूलबॉक्स तयार करण्यासाठी, पुढील सूचनांचे अनुसरण करा
  [टूलबॉक्स तयार करा आणि व्यवस्थापित करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  किंवा [टूलबॉक्सची द्रुत सुरुवात](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- प्रकल्पावरील **Foundry User** भूमिका
  ([पूर्वअटी](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- हा [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  साइन इन केलेला असावा `az login` प्रकल्पाची मालकी असलेल्या टेनंटमध्ये.
- MCP Inspector साठी Node.js 26.14.0 LTS आणि Python क्लायंटसाठी Python 3.13.

### टूलबॉक्सचा एंडपॉइंट मिळवा

वापरा **ग्राहक** एंडपॉइंट. यांपैकी एक करा:

- VS Code मध्ये, निवडा **Foundry Toolkit** Activity Bar मध्ये. My Resources अंतर्गत
  **तुमचा प्रकल्प विस्तृत करा, नंतर**, तुमचा प्रकल्प विस्तृत करा, नंतर **Tools**. टॅबवर **Toolboxes**
  टॅबमध्ये, **Endpoint URL** स्तंभातील मूल्य कॉपी करा.
- किंवा चालवा `azd ai toolbox show <toolbox-name>` आणि वरील
  ग्राहक नमुन्यावरून URL तयार करा.

तो पर्यावरण चलामध्ये साठवा. PowerShell मध्ये:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash मध्ये:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## पायरी 1: साइन इन करा आणि टोकन मिळवा

Inspector ला bearer token आवश्यक आहे. Foundry साठी अल्पकालीन Entra टोकन मिळवा आणि
ते पर्यावरण चलामध्ये ठेवा. टोकन URL मध्ये कधीही ठेवू नका.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> टोकनला पासवर्डप्रमाणे जपा. ते छापू नका, शेअर करू नका किंवा कमिट करू नका.
> कमांड लाइनवर टाइप केलेली टोकन्स शेल इतिहासात किंवा प्रक्रिया
> यादीत दिसू शकतात, म्हणून काम पूर्ण झाल्यावर चल रिकामे करा (पहा
> [साफसफाई](#clean-up-when-you-finish)).

## पायरी 2: MCP Inspector वापरून साधनांची यादी मिळवा

पिन केलेला Inspector CLI टूलबॉक्सविरुद्ध चालवा. तो `tools/list` पाठवतो आणि
निकाल छापतो.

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

निकालातील प्रत्येक साधनामध्ये `name`एक `description`एक `inputSchema`आणि
टूलबॉक्स साधनांसाठी, एक `_meta.tool_configuration.require_approval` मूल्य असते. तो
छापताना Inspector संवेदनशील हेडर लपवतो. Inspector च्या अधिक पर्यायांसाठी, पहा
पहा [सर्व्हरची तपासणी आणि डीबग करा](../13-mcp-inspector/README.md).

## पायरी 3: Python वापरून साधनांची यादी मिळवा

ही [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) स्क्रिप्ट वापरून साइन इन करते
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
जे तुमचे `az login` सत्र पुन्हा वापरते. ती टूलबॉक्सशी जोडते, प्रत्येक
साधनाची यादी मिळवते आणि प्रत्येक साधनाचे नाव, मंजुरीची सेटिंग व वर्णन छापते. ती कधीही
साधन कॉल करत नाही आणि टोकन छापत नाही.

या `16-foundry-toolbox/python` फोल्डरमधून:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

स्क्रिप्ट वाचते `TOOLBOX_ENDPOINT` पर्यावरणातून. त्याऐवजी तुम्ही
`.env.example` मध्ये `.env` कॉपी करून एंडपॉइंट तेथे पेस्ट करू शकता; `.env` याकडे
Git दुर्लक्ष करतो. चल उपलब्ध नसल्यास, साइन इन करण्यापूर्वीच स्क्रिप्ट थांबते.

स्क्रिप्टचा मुख्य भाग टोकन हेडर म्हणून पाठवतो आणि साधनांची विनंती करतो:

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

`mode="auto"` सर्व्हरला आवश्यकता असल्यास क्लायंटला जुना कनेक्शन हँडशेक वापरण्याची मुभा देते
स्क्रिप्ट क्लायंटने प्रत्यक्षात वाटाघाटी केलेली प्रोटोकॉल आवृत्ती छापते, त्यामुळे तुमच्या टूलबॉक्सने कोणती आवृत्ती वापरली ते तुम्ही पाहू शकता.
तुमच्या टूलबॉक्सने कोणती आवृत्ती वापरली ते तुम्ही पाहू शकता.

उदाहरणार्थ आउटपुट (फक्त उदाहरणासाठी; तुमच्या साधनांची नावे, आवृत्ती आणि वर्णने
वेगळी असतील):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

जर `send_email` एजंटने वापरली असती, तर एजंटच्या कोडने साधन कॉल करण्यापूर्वी
वापरकर्त्याला विचारणे आवश्यक असते.

## इतर भाषा

Microsoft टूलबॉक्स इंटिग्रेशन्स फक्त **Python आणि .NET साठी** ठेवते, म्हणून या
धड्यात TypeScript, Java किंवा Rust नमुने समाविष्ट नाहीत. दुसऱ्या भाषेतून टूलबॉक्स कॉल करण्यासाठी, तुम्ही साधा MCP Streamable HTTP क्लायंट वापराल, स्वतःचे
टोकन मिळवाल
Entra साठी `https://ai.azure.com/.default`आणि होस्ट केलेल्या एजंटचा
रनटाइम करार स्वतः लागू कराल
([होस्ट केलेल्या एजंटसह टूलबॉक्स वापरा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
सानुकूल साइन-इन कोडशिवाय ते दाखवता येईल तेव्हा इतर भाषांसाठीचे नमुने नियोजित आहेत.
इतर भाषांसाठीचे नमुने नियोजित आहेत.

## समस्यानिवारण

| लक्षण | काय तपासावे |
| --- | --- |
| HTTP 401 | टोकनची मुदत संपली आहे किंवा चुकीची व्याप्ती वापरली आहे. यासाठी नवीन टोकन मिळवा `https://ai.azure.com/.default`. |
| HTTP 403 | प्रवेशाच्या दोन तपासण्या आहेत: टूलबॉक्सला कॉल करणारी तुमची ओळख आणि टूलबॉक्सकडून कॉल होणारे प्रत्येक डाउनस्ट्रीम साधन. आधी प्रकल्प, आवृत्ती आणि तुमची भूमिका तपासा; पहा [टूलबॉक्स प्रमाणीकरण](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| साधने नाहीत किंवा अपेक्षेपेक्षा कमी आहेत | टूलबॉक्सचे नाव आणि डीफॉल्ट आवृत्तीमध्ये साधने आहेत का ते तपासा. MCP, A2A किंवा OpenAPI साधनांसाठी त्यांची कनेक्शन्स आणि परवानग्या तपासा. अंगभूत साधनांची तरतूद अद्याप सुरू असू शकते; काही सेकंद थांबून पुन्हा प्रयत्न करा. |
| नवीन आवृत्तीची साधने दिसत नाहीत | ग्राहक एंडपॉइंट फक्त डीफॉल्ट आवृत्ती उपलब्ध करून देतो. [आवृत्तीला प्रोत्साहन द्या](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), किंवा विकासक एंडपॉइंट वापरून तिची चाचणी करा. |
| इतर काही | पुढे जा [समस्यानिवारण](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) आणि [शोधातील अपयशांचे निदान करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). समर्थन विनंत्यांमध्ये टोकन कधीही समाविष्ट करू नका. |

## तुमची समज तपासा

1. व्यवस्थापित MCP एंडपॉइंट कोणता आहे: Foundry Toolkit की Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit हे VS Code विस्तार आहे.*
2. एखादे साधन असे चिन्हांकित केलेले आहे `require_approval=always`.
   `tools/call` ज्याला कोणीही मंजुरी दिली नाही, त्याला नकार देईल का? *नाही. तुमच्या एजंटच्या कोडने वापरकर्त्याला आधी विचारले पाहिजे
   आधी.*
3. एजंटमध्ये ग्राहक एंडपॉइंट का वापरावा? *तो नेहमी डीफॉल्ट
   आवृत्ती उपलब्ध करून देतो, त्यामुळे एजंटचा कोड न बदलता तुम्ही नवीन आवृत्तीला प्रोत्साहन देऊ शकता.*

## सारांश आणि पुढील पायरी

Foundry Toolbox मध्ये अनेक प्रकारची साधने एका MCP एंडपॉइंटमागे उपलब्ध असतात आणि त्यासाठी Microsoft Entra ID ने साइन इन केलेले असते.
तुम्ही Inspector आणि Python वापरून त्याची साधने सूचीबद्ध केली
त्यांपैकी कोणतेही साधन न चालवता. लक्षात ठेवा, [साफसफाई करा](#clean-up-when-you-finish),
आणि मग परत जा [शिकण्याच्या मार्गावर](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->