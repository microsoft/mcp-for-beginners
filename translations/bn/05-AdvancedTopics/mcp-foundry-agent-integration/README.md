# Microsoft Foundry এজেন্টকে বর্তমান MCP-এর সঙ্গে সংযুক্ত করুন

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python ব্যবহার করুন **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, এবং `openai` **3.44.0**, যা পিন করা আছে
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**পর্যায় ৫ · উন্নত · আনুমানিক ৬০–১২০ মিনিট**, সেটআপ, ডাউনলোড
এবং ক্লাউড প্রভিশনিং বাদে। সম্পন্ন করুন [মডিউল ০৯](../../09-CaseStudy/README.md)
এবং [পর্যায় ৩-এর Entra পাঠটি](../mcp-security-entra/README.md)। অফলাইন
পরীক্ষাগুলোর জন্য Foundry project প্রয়োজন হয় না; লাইভ ব্রিজের জন্য হয়।
ভূমিকা-ভিত্তিক অ্যাক্সেস নিয়ন্ত্রণ (RBAC) নির্ধারিত ভূমিকার মাধ্যমে অনুমতি প্রদান করে।

## শেখার লক্ষ্য

- একটি বাস্তব MCP সার্ভার শনাক্ত করুন এবং এর টুলগুলো Foundry এজেন্টের জন্য উপলভ্য করুন।
- একটি project endpoint এবং বিদ্যমান model deployment কনফিগার করুন।
- অফিশিয়াল, সংস্করণ-পিন করা MCP client-এর মাধ্যমে এজেন্টের function call রাউট করুন।
- অনুমোদন আবশ্যক করুন, উৎসের ডেটা সংরক্ষণ করুন এবং টুলের ব্যর্থতা জানান।
- অ্যাপ্লিকেশন দ্বারা তৈরি conversation ও agent version পরিষ্কার করুন।

## হোস্ট-সাইড ব্রিজ কেন ব্যবহার করবেন

এই উদাহরণে ব্যবহার করা হয়েছে **Foundry function tools এবং অফিশিয়াল MCP client**
টুল অর্কেস্ট্রেট করতে, অনুমোদন চাইতে এবং প্রতিক্রিয়া সামলাতে। এটি
ধরে নেয় না যে হোস্ট করা native-MCP connector লক্ষ্য সংস্করণটি সমর্থন করে।

এই [ব্রিজটি](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) তৈরি করে একটি `PromptAgentDefinition` যাতে থাকে
`FunctionTool` MCP সার্ভার থেকে আবিষ্কৃত schema। স্থানীয় হোস্ট অনুমোদিত function call কার্যকর করে
অনুমোদিত function call ব্যবহার করে `Client(..., mode="2026-07-28")`, তারপর পাঠায়
`function_call_output` Foundry Responses API-এর মাধ্যমে আইটেমগুলো ফেরত।
অনুমতি-তালিকায় কেবল পঠনযোগ্য `route_query` টুলটি রয়েছে।

Microsoft Foundry হলো পণ্যের নাম; Python package-টির নাম অপরিবর্তিত থাকে
`azure-ai-projects`. ইনস্টল করা SDK ব্যবহার করে `agents.create_version` এবং
`get_openai_client()`, পুরোনো Persistent Agents API-এর threads/ও runs নয়।
প্রতিটি Responses অনুরোধে থাকে একটি `AgentReference` যা তৈরি করা
সংস্করণে পিন করা। ব্রিজটি শুধু preview-তে থাকা agent endpoint ব্যবহার করে না বা অন্য কোনো প্রক্রিয়ায় তৈরি করা সর্বশেষ সংস্করণে নীরবে স্যুইচ করে না।
Bridge বনাম Toolkit বনাম Toolbox

## এই পাঠের ব্রিজটি কোর্সের একটি ধরন, Microsoft-এর পণ্য নয়: আপনার হোস্ট

কোড Foundry এজেন্টকে function tool হিসেবে MCP টুল দেয় এবং প্রতিটি
কলের অনুমোদন দেয়।
। [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ভিন্ন: এটি Foundry project-এ একটি পরিচালিত MCP endpoint। Toolbox-এর কোনো টুল
চিহ্নিত `require_approval=always` ব্লক করে না `tools/call`, তাই এজেন্টের কোডকে
এখনও আগে ব্যবহারকারীর অনুমতি চাইতে হবে, যেমন এই ব্রিজটি করে। Toolbox-এর
MCP 2026-07-28 **সামঞ্জস্য পরীক্ষা করা হয়নি**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) হলো
VS Code extension। তিনটির তুলনা দেখুন
[Toolkit বনাম Toolbox বনাম bridge](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## ব্রিজটি চালান

এজেন্ট তৈরি করা এবং মডেল চালানোর জন্য খরচ হতে পারে; বাজেটসহ অনুমোদিত
project ব্যবহার করুন।

থেকে `05-AdvancedTopics`পিন করা requirements ইনস্টল করুন, সাইন ইন করুন
`az login`এবং দেখানো endpoint ব্যবহার করুন **আপনার** Foundry project-এ:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

আপনার পরিচয়কে প্রয়োজনীয় project ও model permission দিন। মডেল,
টুল এবং অঞ্চলভেদে উপলভ্যতা ভিন্ন হয়; নির্দিষ্ট অঞ্চলের তালিকা বা হার্ডকোড করা model name-এর ওপর নির্ভর না করে আপনার project-এ সেগুলো যাচাই করুন।
ব্রিজটি চালু করে

.py [advanced_serverএকটি](../../../../05-AdvancedTopics/samples/advanced_server.py) স্থানীয় stdio subprocess হিসেবে। প্রতিটি অনুরোধ করা টুলের জন্য তার সুনির্দিষ্ট argument
ও ধরন পরীক্ষা করুন
অনুমোদন করতে। অন্য যেকোনো ইনপুট অপারেশন প্রত্যাখ্যান করে। এজেন্ট `yes` অনুমতি-তালিকা বাড়াতে পারে না। সর্বোচ্চ ছয়টি response-এর পর loop থেমে যায়।
টুলের ফলাফলে একটি

ক্ষেত্র থাকে, যা উৎস-পরিচিতি সংরক্ষণ করে। একটি উৎসের লেবেল `source` বাহ্যিক উদ্ধৃতি নয়; এর বদলে web search ব্যবহার করলে URL ও তারিখ সংরক্ষণ করুন
এবং দাবিগুলো স্বতন্ত্রভাবে যাচাই করুন। টুলের আউটপুটকে বিশ্বস্ত নির্দেশনা হিসেবে গণ্য করবেন না।
নোটবুকসমূহ

## একই ব্রিজ চালাতে ব্যবহার করুন

Python notebook [।](./mcp_support_python.ipynb) ।
এই [অফলাইন notebook](./mcp_support_local.ipynb) Azure credential ছাড়াই discovery, tools,
resources, prompts এবং MRTR নিয়ে অনুশীলন করায়।

স্থানীয় notebook-এ Foundry চালানোর আগে সংযোগ এবং টুল-অর্কেস্ট্রেশনের সীমারেখা শেখানো হয়।
সীমানা পরীক্ষা করুন

## পরীক্ষাগুলো বর্তমান Foundry SDK model type তৈরি করে, ক্লাউড client-কে mock করে

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

এবং পাঠের সার্ভারের সঙ্গে একটি প্রকৃত আধুনিক MCP client সংযুক্ত করে। এগুলো পরীক্ষা করে
অনুমোদন ও প্রত্যাখ্যান, ফলাফল জমা, অজানা টুল প্রত্যাখ্যান এবং পরিষ্কার করা।
প্রোগ্রামটি কেবল তার তৈরি করা conversation ও agent version মুছে দেয়।
পরিষ্কার করার ব্যর্থতাসহ ত্রুটিগুলো দৃশ্যমান থাকে।
অফলাইন পরীক্ষাগুলো লাইভ Foundry agent তৈরি, model চালানো,

বিলিং বা Entra অনুমোদন পরীক্ষা করে না; এগুলোর জন্য কনফিগার করা resource ও
credential প্রয়োজন। পরীক্ষাগুলো native hosted MCP adapter-এর
সামঞ্জস্যও প্রতিষ্ঠা করে না। যাচাই না করা পর্যন্ত ব্রিজটি
হোস্ট করা MCP tool দিয়ে প্রতিস্থাপন করবেন না
এর discovery, version negotiation,
HTTP routing, [একাধিক রাউন্ড-ট্রিপের অনুরোধ](../mcp-protocol-features/README.md#mrtr)
(MRTR)এবং অনুমোদন-সংক্রান্ত আচরণ। MRTR-এর মাধ্যমে সার্ভার প্রতিক্রিয়া পাওয়ার পর client-কে অপারেশনটি পুনরায় চেষ্টা করার আগে ইনপুট চাইতে পারে।
ডিপ্লয়মেন্ট নিরাপত্তা

## stdio-এর ক্ষেত্রে, পরিবেশ বা managed identity থেকে provider credential সংগ্রহ করুন

। Foundry token কখনো MCP token হিসেবে পাঠাবেন না। দূরবর্তী MCP resource-এর
নিজস্ব audience-bound credential, সুরক্ষিত resource-এর metadata এবং
অনুমোদন যাচাই প্রয়োজন; দেখুন
Entra ID [।](../mcp-security-entra/README.md).
সহজ উপায় হিসেবে অনিয়ন্ত্রিত custom Authorization header বা স্বয়ংক্রিয় অনুমোদন
ব্যবহার করবেন না।

## অনুশীলন

অনুমতি-তালিকাভুক্ত fixture tool-টি পরীক্ষিত কোনো একটি দিয়ে প্রতিস্থাপন করুন
[সার্চ টুল](../web-search-mcp/README.md)। এর schema ও উৎসের
URL সংরক্ষণ করুন, অনুমোদন আবশ্যক করুন এবং প্রত্যাখ্যাত কল ও rate-limit
ব্যর্থতার জন্য পরীক্ষা যোগ করুন। ক্লাউড অনুশীলন কেবল অনুমোদিত project ও বাজেট থাকলেই চালান।

## যাচাই ও পুনরালোচনা

মডেলের টুল-অনুরোধ কি স্বয়ংক্রিয়ভাবে কোনো টুল চালায়? না। ব্রিজটি পরীক্ষা করে
এর অনুমতি-তালিকা এবং ব্যবহারকারীকে সুনির্দিষ্ট argument অনুমোদন করতে বলে। এটি
Foundry-তে আলাদা ফলাফল ফেরত পাঠায় এবং তৈরি করা resource পরিষ্কার করে।

## তথ্যসূত্র

- [Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry prompt agents](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## এরপর কী

**পূর্ববর্তী:** [রিয়েল-টাইম ওয়েব সার্চ](../mcp-realtimesearch/README.md) ·
**পরবর্তী:** [প্রসঙ্গ প্রকৌশল](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->