# Foundry Toolbox কী?

**ঐচ্ছিক—ক্লাউড প্রয়োজন.** এই পাঠটি বিনামূল্যের শিক্ষানবিস ট্র্যাকের অন্তর্ভুক্ত নয়।

**স্তর:** মধ্যবর্তী; ঐচ্ছিক। **পরিকল্পিত সময়:** এর জন্য ১৫ মিনিট
হাতে-কলমে ধাপগুলো, যদি আপনার আগে থেকেই একটি toolbox থাকে;
পড়াসহ ৩০–৪৫ মিনিট। **পূর্বশর্ত:** [একটি ক্লায়েন্ট তৈরি করুন](../02-client/README.md),
[একটি সার্ভার পরিদর্শন ও ডিবাগ করুন](../13-mcp-inspector/README.md), এবং
[Toolkit, Toolbox ও bridge-এর পার্থক্য](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ঐচ্ছিক পথ:** এর পরে [একটি সার্ভার পরিদর্শন ও ডিবাগ করুন](../13-mcp-inspector/README.md);
তারপর ফিরে যান [শেখার পথে](../README.md#your-learning-path).

> [!WARNING]
> **Azure প্রয়োজন (অর্থপ্রদত্ত রিসোর্স).** আপনার একটি Azure subscription, একটি
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> প্রজেক্টে toolbox এবং একটি ডিপ্লয় করা মডেল প্রয়োজন। এগুলো চালু থাকাকালে খরচ হতে পারে। বিনামূল্যের শিক্ষানবিস
> ট্র্যাক অনুসরণ করলে এই পাঠটি এড়িয়ে যান; কোর্সের পরবর্তী কোনো কিছুর জন্য
> এটির প্রয়োজন নেই।

<!-- Separate callouts. -->

> এই পাঠে ব্যবহৃত হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**হোস্ট করা endpoint-সংক্রান্ত সতর্কতা:** এই লক্ষ্যবস্তুটি এই কোর্সের স্থানীয় কোড ও
টুলিংয়ের ক্ষেত্রে প্রযোজ্য, Microsoft-এর হোস্ট করা পরিষেবার ক্ষেত্রে নয়। হোস্ট করা Foundry Toolbox endpoint কোন MCP
revision ব্যবহার করে, এই পাঠ তা নিশ্চিত করে না; কোর্সেও ওই endpoint
এর সঙ্গে পরীক্ষা করা হয়নি `2026-07-28`। কোনো `2026-07-28`
আচরণের ওপর নির্ভর করার আগে দেখে নিন
[Foundry Toolbox-এর নথিপত্র](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
এবং আপনার ক্লায়েন্ট আসলে যে protocol version নিয়ে সমঝোতা করে;
[Step 3-এর script](#step-3-list-tools-with-python) তা দেখায়। অগ্রগতি নথিভুক্ত করুন
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## কাজ শেষ হলে পরিষ্কার করুন

এই পাঠে শুধু toolbox থেকে পড়া হয়, তাই কোনো রিসোর্স তৈরি হয় না। এই পাঠের জন্য
আলাদা করে কোনো toolbox বা প্রজেক্ট তৈরি করে থাকলে, পরে সেটি মুছে ফেলুন, যাতে
এর জন্য আর খরচ না হয়:

1. আপনার shell থেকে access token মুছে ফেলুন (দেখুন [Step 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell-এ, অথবা `unset TOKEN` bash-এ।
2. এটি দিয়ে toolbox মুছুন
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 বা পরবর্তী সংস্করণে, সঙ্গে `microsoft.foundry` extension), অথবা এটি মুছে ফেলুন
   Foundry Toolkit-এর Toolboxes ট্যাব থেকে:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   একটি toolbox মুছে ফেললে এর endpoint কাজ করা বন্ধ করবে।
3. শুধু এই পাঠের জন্য কোনো resource group তৈরি করে থাকলে, Azure portal-এ সেটি মুছে ফেলুন, অথবা চালান
   প্রজেক্ট ফোল্ডার থেকে `azd down` যেটি
   এটি তৈরি করেছে। `azd down` এটি ওই resource group-এর সবকিছু স্থায়ীভাবে মুছে ফেলে,
   তাই শেয়ার করা বা আগে থেকে থাকা কোনো প্রজেক্টে এটি চালাবেন না। দেখুন
   [রিসোর্স পরিষ্কার করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## আপনি যা শিখবেন

এই পাঠ শেষে আপনি পারবেন:

- Foundry toolbox কী এবং এতে কোন ধরনের tool একত্র করা যায়, তা ব্যাখ্যা করতে।
- Agent কীভাবে toolbox-এর সঙ্গে সংযোগ করে, তা বর্ণনা করতে।
- Microsoft Entra ID দিয়ে সাইন ইন করে MCP Inspector
  এবং Python MCP client দিয়ে toolbox-এর tool-এর তালিকা পেতে।
- কেন `require_approval=always` নিজে থেকে কোনো tool call থামায় না, তা ব্যাখ্যা করতে।

## Toolkit, Toolbox ও bridge আলাদা জিনিস

**Foundry Toolkit** একটি VS Code extension। **Foundry Toolbox** একটি পরিচালিত
Foundry প্রজেক্টের MCP endpoint; এই পাঠে এটি নিয়েই আলোচনা করা হয়েছে।
**MCP bridge** এ [পাঠ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
হলো একটি কোর্স-প্যাটার্ন, যেখানে আপনার নিজের কোড MCP tool-গুলোকে একটি agent-এ পাঠায়। দেখুন
এবং [তুলনামূলক সারণি](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ও
শব্দকোষ [।](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox কী?

একটি [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
হলো বাছাই করা tool-এর একটি সেট, যা Foundry প্রকাশ করে **একটি MCP-সামঞ্জস্যপূর্ণ
endpoint-এর মাধ্যমে**. আপনি Foundry প্রজেক্টে এটি একবার তৈরি করেন; এরপর অনুমতিপ্রাপ্ত যেকোনো agent বা MCP client
এর tool খুঁজে পেতে এবং ব্যবহার করতে পারে। প্রতিটি tool-এর credentials থাকে
প্রজেক্টের connection-এ, আপনার agent-এর কোডে নয়।

toolbox-এ প্রতিটি পরিবর্তন একটি অপরিবর্তনীয় **সংস্করণ তৈরি করে।**. প্রথম সংস্করণটি
হয়ে যায় `default_version`; পরবর্তী সংস্করণগুলো agent-দের দেখানোর আগে
promote করতে হবে।

### toolbox-এ যে ধরনের tool একত্র করা যায়

সমর্থিত tool-এর তালিকা [অনুযায়ী](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
একটি toolbox-এ একত্র করা যায়:

- [MCP server](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  যার মধ্যে রয়েছে [connector namespace দ্বারা চালিত পরিচালিত MCP server](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**প্রিভিউ**)
- [OpenAPI tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-to-agent (A2A) tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  automation, Fabric IQ, Work IQ এবং reminder tool
- [Tool search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  যা যোগ করে `tool_search` এবং `call_tool` বড় toolbox-এর জন্য helper
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**প্রিভিউ**)

কিছু agent tool toolbox-এ রাখা যায় না; এর মধ্যে রয়েছে
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
সব অঞ্চলে বা সব মডেলের সঙ্গে সব ধরনের tool পাওয়া যায় না।

## toolbox কীভাবে agent-এর সঙ্গে সংযোগ করে

toolbox হলো Streamable HTTP-এর মাধ্যমে ব্যবহৃত একটি MCP server। কলকারী পাঠায় একটি
Microsoft Entra bearer token, যার scope হলো `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*পাঠ্য বিকল্প:* একটি agent বা MCP client Entra
token দিয়ে একটি toolbox endpoint-এ MCP অনুরোধ পাঠায়। toolbox প্রতিটি call পাঠায় সংশ্লিষ্ট
MCP server, OpenAPI tool, A2A agent বা বিল্ট-ইন tool-এ, এবং ব্যবহার করে
প্রজেক্টের connection-এ সংরক্ষিত credentials।

সংযোগের প্রচলিত উপায়:

- **হোস্ট করা agent** Microsoft-পরিচালিত
  [Python ও .NET ইন্টিগ্রেশনসহ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (দেখুন [হোস্ট করা agent](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** এর সঙ্গে [LangChain-এর সঙ্গে Foundry Toolbox ব্যবহার করুন](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **যেকোনো MCP client**, যেমন MCP Inspector বা এই
  পাঠের Python client, toolbox কোন tool প্রকাশ করে তা যাচাই করতে।

একটি toolbox-এর দুটি [endpoint প্যাটার্ন আছে](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| ভূমিকা | Endpoint | ব্যবহার |
| --- | --- | --- |
| ব্যবহারকারী | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | agent সংযোগ করুন; এটি সর্বদা `default_version` |
| ডেভেলপার | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | নির্দিষ্ট সংস্করণ promote করার আগে পরীক্ষা করুন |

`{project_endpoint}` দেখতে এমন
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### অনুমোদনের দায়িত্ব আপনার agent-এর

একটি toolbox কোনো tool-কে চিহ্নিত করতে পারে `require_approval=always`। endpoint **করে না
বাধা** `tools/call` সেই tool-এর জন্য: কেউ কিছু জিজ্ঞেস না করলেও agent সেটি call করতে পারে।
আপনার agent-এর নিজস্ব কোডে ব্যবহারকারীকে tool-এর নাম ও
আর্গুমেন্ট দেখাতে হবে, সম্মতির জন্য অপেক্ষা করতে হবে এবং তারপরই call করতে হবে। শুধু system prompt দিয়ে
এটি কার্যকর করা যায় না। দেখুন
[tool অনুমোদন কার্যকর করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
এ অনুমোদন-সংক্রান্ত নির্দেশনা [আপনার ক্লায়েন্টে একটি LLM যোগ করুন](../03-llm-client/README.md),
এবং টাইপ করা`yes` অনুমোদন
[পাঠ 5.13-এ](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

tool-এর তালিকা পাওয়া মানে সেগুলো চালানো নয়। এই পাঠের উদাহরণগুলো শুধু tool-এর তালিকা দেখায়।

## শুরু করার আগে

আপনার প্রয়োজন:

- আগে থেকেই toolbox-সহ একটি Foundry প্রজেক্ট। একটি তৈরি করতে অনুসরণ করুন
  [একটি toolbox তৈরি ও পরিচালনা করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  অথবা [toolbox-এর দ্রুত নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- প্রজেক্টে **Foundry User** ভূমিকা
  ([পূর্বশর্ত](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- এবং [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  দিয়ে সাইন ইন করা `az login` প্রজেক্টটির মালিক tenant-এ।
- MCP Inspector-এর জন্য Node.js 26.14.0 LTS এবং Python client-এর জন্য Python 3.13।

### toolbox endpoint খুঁজে নিন

ব্যবহার করুন **consumer** endpoint। যেকোনো একটি পদ্ধতি:

- VS Code-এ নির্বাচন করুন **Activity Bar-এ** ।
  **My Resources**, এর অধীনে আপনার প্রজেক্টটি প্রসারিত করুন, তারপর **Tools**. এর **Toolboxes**
  ট্যাবে **Endpoint URL** কলামের মান কপি করুন।
- অথবা চালান `azd ai toolbox show <toolbox-name>` এবং ওপরের consumer প্যাটার্ন থেকে URL তৈরি করুন।
  এটি একটি environment variable-এ রাখুন। PowerShell-এ:

bash-এ:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Step 1: সাইন ইন করে token নিন

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Inspector-এর একটি bearer token প্রয়োজন। Foundry-এর জন্য স্বল্পমেয়াদি Entra token নিন এবং

সেটি একটি environment variable-এ রাখুন। URL-এ কখনো token রাখবেন না।
PowerShell:

bash:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

টোকেনকে পাসওয়ার্ডের মতো গোপন রাখুন। এটি দেখাবেন না, শেয়ার করবেন না বা commit করবেন না।

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> কমান্ড লাইনে টাইপ করা token shell history বা process
> তালিকায় থেকে যেতে পারে, তাই কাজ শেষ হলে variable-টি মুছে ফেলুন
> দেখুন (পরিষ্কার করুন
> [Step 2: MCP Inspector দিয়ে tool-এর তালিকা পান](#clean-up-when-you-finish)).

## toolbox-এর বিরুদ্ধে নির্দিষ্ট Inspector CLI চালান। এটি পাঠায়

এবং `tools/list` ফলাফল দেখায়।
PowerShell:

bash:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

ফলাফলের প্রতিটি tool-এ থাকে একটি

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

, একটি `name`, একটি `description`, এবং, `inputSchema`toolbox tool-এর ক্ষেত্রে, একটি
মান। `_meta.tool_configuration.require_approval` Inspector আউটপুটে সংবেদনশীল header দেখানোর সময় সেগুলো আড়াল করে। Inspector-এর আরও
বিকল্পের জন্য দেখুন
একটি সার্ভার পরিদর্শন ও ডিবাগ করুন [Step 3: Python দিয়ে tool-এর তালিকা পান](../13-mcp-inspector/README.md).

## এই

script-টি সাইন ইন করে [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) যা আপনার
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
session পুনর্ব্যবহার করে। এটি toolbox-এর সঙ্গে সংযোগ করে, প্রতিটি `az login` tool-এর তালিকা নেয় এবং প্রতিটির নাম, অনুমোদন সেটিং ও বিবরণ দেখায়। এটি কখনো
কোনো tool call করে না এবং token-ও দেখায় না।
এই

ফোল্ডার থেকে: `16-foundry-toolbox/python` script-টি পড়ে

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

environment থেকে। এর বদলে আপনি কপি করতে পারেন `TOOLBOX_ENDPOINT` এখানে
`.env.example` এবং সেখানে endpoint পেস্ট করতে পারেন; `.env` Git এটি উপেক্ষা করে। variable না থাকলে, সাইন ইন করার আগেই script-টি থেমে যায়। `.env` script-এর মূল অংশটি token-কে header হিসেবে পাঠায় এবং tool-গুলোর তালিকা চায়:
server-এর প্রয়োজন হলে client-কে পুরোনো connection handshake-এ ফিরে যেতে দেয়।

script-টি client যে protocol version নিয়ে সমঝোতা করেছে তা দেখায়, ফলে আপনার toolbox কোনটি ব্যবহার করেছে তা দেখতে পারেন।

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

`mode="auto"` নমুনা আউটপুট
শুধু উদাহরণ; আপনার tool-এর নাম, সংস্করণ ও বিবরণ
ভিন্ন হবে।

যদি (কোনো agent ব্যবহার করত, তাহলে agent-এর কোডে call করার আগে
ব্যবহারকারীকে জিজ্ঞাসা করতে হতো।):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

অন্যান্য ভাষা `send_email` Microsoft শুধু
Python ও .NET-এর জন্য toolbox ইন্টিগ্রেশন রক্ষণাবেক্ষণ করে, তাই এই

## পাঠে TypeScript, Java বা Rust-এর নমুনা নেই। অন্য ভাষা থেকে toolbox call করতে

সাধারণ MCP Streamable HTTP client ব্যবহার করতে হবে, নিজের **Entra token নিতে হবে** এবং হোস্ট করা agent-এর
runtime contract নিজে বাস্তবায়ন করতে হবে
হোস্ট করা agent-এর সঙ্গে toolbox ব্যবহার করুন
অন্যান্য ভাষার নমুনা পরে যোগ করার পরিকল্পনা আছে, যখন সেটি `https://ai.azure.com/.default`নিজস্ব sign-in কোড ছাড়াই দেখানো যাবে।
সমস্যা সমাধান
([লক্ষণ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
যা যাচাই করবেন
HTTP 401

## token-এর মেয়াদ শেষ হয়েছে বা ভুল scope ব্যবহার করেছে। এর জন্য নতুন token নিন

| HTTP 403 | দুটি access check রয়েছে: আপনার পরিচয় দিয়ে toolbox call করা এবং toolbox দিয়ে প্রতিটি downstream tool call করা। প্রথমে প্রজেক্ট, সংস্করণ ও আপনার ভূমিকা যাচাই করুন; দেখুন |
| --- | --- |
| Toolbox authentication | কোনো tool নেই, অথবা প্রত্যাশার চেয়ে কম `https://ai.azure.com/.default`. |
| toolbox-এর নাম এবং default সংস্করণে tool-গুলো আছে কি না যাচাই করুন। MCP, A2A বা OpenAPI tool-এর ক্ষেত্রে তাদের connection ও অনুমতি যাচাই করুন। বিল্ট-ইন tool প্রস্তুত হতে কিছুটা সময় লাগতে পারে; কয়েক সেকেন্ড অপেক্ষা করে আবার চেষ্টা করুন। | প্রজেক্টে [প্রয়োজনীয় শর্ত](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| এর মালিক tenant-এ সাইন ইন করা। | পরিষ্কার করুন |
| নতুন সংস্করণের টুলগুলো দেখা যায় না | consumer endpoint শুধু ডিফল্ট সংস্করণটি পরিবেশন করে। [সংস্করণটি প্রমোট করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), অথবা developer endpoint দিয়ে এটি পরীক্ষা করুন। |
| অন্য কিছু | অনুসরণ করুন [সমস্যা সমাধান করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) এবং [ডিসকভারি ব্যর্থতা নির্ণয় করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)। সহায়তার অনুরোধে কখনো টোকেন অন্তর্ভুক্ত করবেন না। |

## আপনার বোঝাপড়া যাচাই করুন

1. পরিচালিত MCP endpoint কোনটি: Foundry Toolkit, নাকি Foundry Toolbox?
   *Foundry Toolbox। Foundry Toolkit হলো VS Code এক্সটেনশন.*
2. একটি টুলকে চিহ্নিত করা হয়েছে `require_approval=always`। toolbox কি এমন একটি টুল প্রত্যাখ্যান করবে
   `tools/call` যেটি কেউ অনুমোদন করেনি? *না। আপনার এজেন্টের কোডে ব্যবহারকারীকে
   আগে জিজ্ঞেস করতে হবে.*
3. এজেন্টে consumer endpoint কেন ব্যবহার করবেন? *এটি সর্বদা ডিফল্ট
   সংস্করণটি পরিবেশন করে, তাই এজেন্টের কোড পরিবর্তন না করেই আপনি নতুন সংস্করণ প্রমোট করতে পারেন.*

## সারসংক্ষেপ ও পরবর্তী ধাপ

একটি Foundry toolbox অনেক ধরনের টুলকে একটি MCP endpoint-এর আড়ালে রাখে; এতে সাইন ইন করা হয়
Microsoft Entra ID দিয়ে। আপনি Inspector ও Python ব্যবহার করে এর টুলগুলো তালিকাভুক্ত করেছেন
এগুলোর কোনোটিই চালানো ছাড়াই। মনে রাখবেন [পরিষ্কার করে নিতে](#clean-up-when-you-finish),
তারপর ফিরে যান [শেখার পথে](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->