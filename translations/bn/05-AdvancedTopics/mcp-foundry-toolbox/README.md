# Foundry Toolbox দিয়ে হোস্ট করা এজেন্ট তৈরি করুন

**ঐচ্ছিক – ক্লাউড প্রয়োজন.** এই পাঠটি বিনামূল্যের প্রাথমিক ট্র্যাকের অন্তর্ভুক্ত নয়।

**পর্যায় ৫ · উন্নত · ঐচ্ছিক.** **সময় লাগবে:** ৬০–৯০ মিনিট,
ক্লাউড রিসোর্স প্রস্তুত করার সময় বাদে। **পূর্বশর্ত:**
[Foundry Toolbox কী?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(পাঠ ৩.১৬) এবং
[Foundry এজেন্টের সঙ্গে MCP সংযুক্ত করুন](../mcp-foundry-agent-integration/README.md)
(পাঠ ৫.১৩).

> [!WARNING]
> **Azure প্রয়োজন (অর্থপ্রদত্ত রিসোর্স).** আপনার একটি Azure সাবস্ক্রিপশন, একটি
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> প্রজেক্টে একটি toolbox এবং ডেপ্লয় করা মডেল লাগবে। এই রিসোর্সগুলো চালু
> থাকলে খরচ হতে পারে। বিনামূল্যের প্রাথমিক ট্র্যাক অনুসরণ করলে এই পাঠটি এড়িয়ে যান;
> কোর্সের পরবর্তী কোনো পাঠ এর ওপর নির্ভরশীল নয়। শেষ হলে অনুসরণ করুন
> [শেষ হলে পরিষ্কার করুন](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**হোস্ট করা এন্ডপয়েন্ট সম্পর্কে সতর্কতা:** এই লক্ষ্য এই কোর্সের স্থানীয় কোড ও
টুলিংয়ের ক্ষেত্রে প্রযোজ্য, Microsoft-এর হোস্ট করা পরিষেবার ক্ষেত্রে নয়। এই পাঠে হোস্ট করা Foundry Toolbox এন্ডপয়েন্ট কোন MCP
সংশোধনটি ব্যবহার করে তা প্রত্যয়ন করা হয়নি, এবং কোর্সে ওই এন্ডপয়েন্টকে
এর সঙ্গে পরীক্ষা করা হয়নি `2026-07-28`। এখানকার নমুনাগুলো toolbox-কে
Microsoft-এর এজেন্ট লাইব্রেরির মাধ্যমে কল করে, তাই এগুলো কোনো প্রোটোকল সংস্করণ দেখায় না।
কোনো `2026-07-28` আচরণের ওপর নির্ভর করার আগে
[Foundry Toolbox-এর ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
দেখুন এবং চালান
[পাঠ ৩.১৬-এর তালিকা স্ক্রিপ্ট](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
যা আপনার toolbox যে সংস্করণ নিয়ে সমঝোতা করে তা দেখায়। অগ্রগতি ট্র্যাক করুন
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## আপনি যা শিখবেন

এই পাঠের শেষে আপনি পারবেন:

- Python বা .NET-এ একটি হোস্ট করা এজেন্ট চালাতে, যা Foundry
  toolbox থেকে তার টুল পায়।
- দেখাতে যে `require_approval=always` নিজে থেকে কোনো টুল কল থামায় না, এবং
  একটি কলার-সাইড অনুমোদন যাচাই যোগ করতে, যা প্রথমে ব্যবহারকারীর কাছে অনুমতি চায়।
- একটি এজেন্টকে নির্দিষ্ট toolbox সংস্করণে স্থির রাখতে এবং প্রমোশন কীভাবে কাজ করে তা ব্যাখ্যা করতে।
- বড় toolbox-এর জন্য কখন টুল সার্চ চালু করতে হবে তা ব্যাখ্যা করতে।
- একটি toolbox কীভাবে ব্যবহারকারীর হয়ে downstream টুলে সাইন ইন করে তা বর্ণনা করতে।

## Toolkit, Toolbox এবং bridge এক জিনিস নয়

**Foundry Toolkit** একটি VS Code এক্সটেনশন, যা একটি
toolbox-এর জন্য প্রাথমিক কোড তৈরি করতে পারে। **Foundry Toolbox** এই পাঠে ব্যবহৃত managed MCP এন্ডপয়েন্ট।
**MCP bridge** এর [পাঠ ৫.১৩](../mcp-foundry-agent-integration/README.md) হলো
একটি কোর্স-পদ্ধতি, যেখানে আপনার নিজস্ব কোড MCP টুলগুলোকে এজেন্টে পাঠায়। দেখুন
[তুলনামূলক সারণি](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
এবং এই শব্দগুলোর শব্দকোষের এন্ট্রি
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) এবং
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## নমুনাটি কীভাবে কাজ করে

প্রতিটি নমুনায় দুটি প্রোগ্রাম আছে:

- একটি **হোস্ট করা এজেন্ট** যা Responses প্রোটোকল পরিবেশন করে
  `http://localhost:8088`। এটি MCP দিয়ে আপনার toolbox-এর সঙ্গে সংযোগ করে
  Microsoft Entra টোকেন ব্যবহার করে এবং মডেলকে টুল বেছে নিতে দেয়।
- একটি ছোট **কলার** যা এজেন্টকে একটি প্রশ্ন পাঠায়। এজেন্ট যখন
  অনুমোদন-প্রয়োজন এমন কোনো টুল চালাতে চায়, তখন কলার টুলের নাম ও
  আর্গুমেন্ট দেখায় এবং চালানোর আগে `y/N` আপনার কাছে অনুমতি চায়।

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*টেক্সট বিকল্প:* আপনি কলারকে একটি প্রশ্ন করেন, আর কলার সেটি পাঠায়
হোস্ট করা এজেন্টের কাছে। এজেন্ট toolbox-এর টুলগুলোর তালিকা পায়। মডেল যখন অনুমোদন
প্রয়োজন এমন টুল বেছে নেয়, তখন এজেন্ট সেটি কল করার বদলে একটি অনুমোদনের
অনুরোধ ফেরত দেয়। কলার আপনাকে টুলের নাম ও আর্গুমেন্ট দেখায় এবং জানতে চায় `y`.
এটি আপনার উত্তর একই কথোপকথনে ফেরত পাঠায়। আপনি অনুমোদন দিলেই এজেন্ট টুলটি কল করে;
নইলে টুল ব্যবহার না করেই উত্তর দেয়।

| ভাষা | হোস্ট করা এজেন্ট | কলার | অনুমোদন যাচাই |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

সেটআপ ও চালানোর ধাপগুলো আছে [Python README-তে](python/README.md) এবং
[.NET README-তে](dotnet/README.md).

## অনুমোদন যাচাই আপনার কোডের দায়িত্ব

একটি toolbox-এ আপনি কোনো টুলকে চিহ্নিত করতে পারেন `require_approval=always`
([কনফিগার করুন require_approval একটি টুলে](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ওই সেটিংটি হলো **মেটাডেটা**. toolbox-এর MCP এন্ডপয়েন্ট **ব্লক করে না**
`tools/call` ওই টুলটির জন্য, তাই কেউ কিছু জিজ্ঞেস না করলেও এজেন্ট সেটি কল করতে পারে। সিস্টেম প্রম্পটে
"সবসময় আগে জিজ্ঞেস করো"-এর মতো বাক্য থাকলেও কিছু বাধ্যতামূলক হয় না। এজেন্ট চালানো
কোডকে থামতে হবে, ব্যবহারকারীকে জিজ্ঞেস করতে হবে এবং কেবল হ্যাঁ পাওয়ার পর আবার চালু হতে হবে। দেখুন
টুল অনুমোদন কার্যকর করুন
[এজেন্ট ফ্রেমওয়ার্কগুলো সাহায্য করে, তবে সেগুলো যাচাইয়ের কাজ করে না:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Python-এ,

- টুলটির `FoundryToolbox` মেটাডেটা পড়ে `require_approval` যখন আপনি সেট করেন না
  , এবং ওই টুলের কলকে `approval_mode`এ পরিণত করে
  `mcp_approval_request`.
- .NET-এ, `AddFoundryToolboxes` মোড়ক দেয় `always` টুলগুলোকে, যাতে সেগুলো একটি
  চালানোর বদলে অনুমোদনের অনুরোধ তৈরি করে।

উভয় ক্ষেত্রেই শুধু **তৈরি হয়** অনুরোধটি। কাউকে তবু সেটি একজন ব্যক্তিকে দেখাতে হবে
এবং উত্তরটি ফেরত পাঠাতে হবে। এই নমুনাগুলোতে সেটি করে কলার, আর সিদ্ধান্তটি
নেওয়া হয় একটি ছোট ফাংশনের মাধ্যমে, যা আপনি পরীক্ষা করতে পারেন:

- আপনি টাইপ করলেই এটি অনুমোদন করে `y` অথবা `yes`.
- এটি **প্রত্যাখ্যান করে** অন্য সবকিছু—খালি লাইনসহ।
- এটি **প্রত্যাখ্যান করে** যখন জিজ্ঞেস করার মতো কেউ থাকে না (যেমন, ইনপুট পাইপ করা হলে বা
  প্রোগ্রামটি CI-তে চললে).
- এটি **প্রত্যাখ্যান করে** এমন অনুরোধ, যা এটি পায়নি; অথবা যাতে টুলের নাম নেই কিংবা
  আর্গুমেন্ট JSON অবজেক্ট নয়।
- এটি উত্তর পাঠায় একটি `mcp_approval_response` হিসেবে, মিল থাকা
  `approval_request_id`সহ, একই কথোপকথনে (`previous_response_id`).

Python (`approval.py`, সংক্ষিপ্ত সংস্করণ; পূর্ণ সংস্করণে প্রত্যাখ্যানের কারণও দেখানো হয়):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) এ একই নিয়ম অনুসরণ করে `ApprovalGate.Decide`.

> [!IMPORTANT]
> **রেসপন্স স্টোরেজ বন্ধ করবেন না.** হোস্ট করা এজেন্ট প্রতিটি মুলতুবি অনুমোদনের অনুরোধ সংরক্ষণ করে,
> যাতে আপনার উত্তরটির সঙ্গে সেটিকে মিলিয়ে নিতে পারে। কলার যদি পাঠায়
> `"store": false`, Python হোস্ট সেই অবস্থা সংরক্ষণ করে না, আর আপনার
> `mcp_approval_response` মেলানো যায় না। নমুনাগুলো কখনো সেট করে না `store`.

Learn ব্যবহারের পরামর্শ দেয় `require_approval: never` যদি না আপনার runtime থামতে,
উত্তর সংগ্রহ করতে এবং আবার চালু হতে পারে। এই নমুনাগুলো তা পারে, তাই এগুলো
`always`রেখে দেয়। কোর্সের অন্যান্য অনুমোদন-সংক্রান্ত উপকরণের সঙ্গে এর তুলনা করুন:

- অনুমোদন-সংক্রান্ত নির্দেশিকা [আপনার ক্লায়েন্টে একটি LLM যোগ করুন](../../03-GettingStarted/03-llm-client/README.md).
- টাইপ-নির্দিষ্ট`yes` অনুমোদন [পাঠ ৫.১৩-এ](../mcp-foundry-agent-integration/README.md).
- [অনুমোদন আপনার এজেন্টের দায়িত্ব](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  পাঠ ৩.১৬-এ।
- নিরাপত্তা [মডিউল](../../02-Security/README.md).

## একটি toolbox সংস্করণ স্থির করুন

toolbox-এ প্রতিটি পরিবর্তন একটি নতুন, অপরিবর্তনীয় **সংস্করণ তৈরি করে**
([toolbox সংস্করণ পরিচালনা করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
প্রথম সংস্করণটি toolbox-এর `default_version`হয়ে যায়। পরবর্তী সংস্করণগুলো
এজেন্টে পৌঁছায় না, যতক্ষণ না আপনি সেগুলো
[ডিফল্ট হিসেবে প্রমোট করেন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

একটি toolbox-এর দুটি এন্ডপয়েন্ট থাকে
([toolbox MCP এন্ডপয়েন্ট নিন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| ভূমিকা | এন্ডপয়েন্ট | আচরণ |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | সবসময় বর্তমানটি পরিবেশন করে `default_version` |
| Developer | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ঠিক সেই সংস্করণটি পরিবেশন করে |

আপনার উপযোগীটি বেছে নিন
([toolbox এন্ডপয়েন্ট বেছে নিন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **ডিফল্ট অনুসরণ করুন** (consumer এন্ডপয়েন্ট)। নতুন সংস্করণ প্রমোট করলে
  পুনরায় ডেপ্লয় না করেই আপনার এজেন্টের টুল বদলে যায়। উভয় নমুনায় এটি ডিফল্ট।
- **একটি সংস্করণ স্থির করুন** (developer এন্ডপয়েন্ট)। আপনার এজেন্ট একই টুল ব্যবহার করে চলে
  যতক্ষণ না আপনি এর কনফিগারেশন বদলান। সংস্করণটি প্রমোট করার আগে পরীক্ষা করতে,
  অথবা একবারে একটি এজেন্টে পরিবর্তন চালু করতে এটি ব্যবহার করুন।

Python নমুনায়, সেট করে একটি সংস্করণ স্থির করুন `TOOLBOX_ENDPOINT` কে
developer এন্ডপয়েন্টে; এটি অগ্রাধিকার পায় `TOOLBOX_NAME`এর ওপর। .NET নমুনাটি
ব্যবহার করে `AddFoundryToolboxes` toolbox-এর নামসহ, যা consumer
এন্ডপয়েন্টে সংযোগ করে এবং ডিফল্ট সংস্করণ অনুসরণ করে।

## বড় toolbox-এ টুল খুঁজুন

toolbox-এ অনেক টুল থাকলে, মডেলে সেগুলোর সব বর্ণনা পাঠানো
প্রসঙ্গ নষ্ট করে এবং ভুল নির্বাচন হওয়ার সম্ভাবনা বাড়ায়।
[টুল সার্চ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
এটি সমাধান করে। যোগ করুন `{"type": "toolbox_search"}` toolbox-এ, অথবা নির্বাচন করুন **টুল
সার্চ** Foundry Toolkit-এ। এরপর `tools/list` toolbox-এর টুলগুলো আড়াল করে এবং
তার বদলে দুটি সহায়ক টুল ফেরত দেয়
([টুল সার্চ যেভাবে কাজ করে](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` একটি স্বাভাবিক ভাষার `query` এবং ঐচ্ছিক `limit`
  (ডিফল্ট ৫, সর্বোচ্চ ১০) নেয়, এবং সবচেয়ে ভালো মেলে এমন টুলের সংজ্ঞাগুলো ফেরত দেয়,
  BM25 দিয়ে র‍্যাঙ্ক করা।
- `call_tool` আবিষ্কৃত টুলটি নাম ধরে চালায়।

Learn-এর পরামর্শ, toolbox-এ ১০–১৫টির বেশি টুল থাকলে টুল সার্চ ব্যবহার করুন। গুরুত্বপূর্ণ
টুলগুলো সহজে খুঁজে পেতে, সেট করুন `pin` অথবা `additional_search_text` কোনো টুলে
([টুল আবিষ্কার সূক্ষ্মভাবে সমন্বয় করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

অনুমোদন তখনও প্রযোজ্য: কলারের যাচাইয়ে দেখা যায় **প্রকৃত** টুলের নাম এবং
অনুমোদনের অনুরোধে থাকা আর্গুমেন্ট, তাই অনুমোদনের আগে সেগুলো মনোযোগ দিয়ে পড়ুন।
`call_tool` টুল সার্চ ব্যবহার করতে নমুনার কোড বদলানোর দরকার নেই।

## ব্যবহারকারীর হয়ে সাইন ইন করুন

আপনার এজেন্ট সবসময় তার নিজস্ব Entra পরিচয় দিয়ে toolbox-এ সাইন ইন করে (আপনার
স্থানীয়ভাবে চালানোর সময় developer credential)। কিছু downstream টুলের এও জানা দরকার
যে **কোন ব্যবহারকারী** অনুরোধ করছেন, যেমন শুধু সেই ব্যবহারকারীর মেইল বা
ফাইল পড়তে। আপনি এটি টুলের **প্রজেক্ট সংযোগে**, সেটআপ করবেন, এজেন্টের
কোডে নয় ([Microsoft Entra ব্যবহারকারী প্রতিনিধি-অনুমোদন কনফিগার করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

সংযোগের জন্য একটি প্রমাণীকরণ ধরন বেছে নিন
([একটি প্রমাণীকরণ ধরন বেছে নিন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| প্রমাণীকরণ ধরন | কার পরিচয়ে কাজ করে | মন্তব্য |
| --- | --- | --- |
| `UserEntraToken` | Foundry বা এজেন্টের পরিচয়, ব্যবহারকারীর হয়ে | আগত এজেন্ট অনুরোধ থেকে ব্যবহারকারীর প্রসঙ্গ ব্যবহার করে |
| `AgentOnBehalfOfUser` (**প্রিভিউ**) | এজেন্টের পরিচয়, ব্যবহারকারীর হয়ে | প্রয়োজন `AgentBlueprint` এন্ডপয়েন্ট স্কিম |
| `OAuth2` | কথোপকথনের সময় ব্যবহারকারী টুলে সাইন ইন করেন | ব্যবহারকারী আলাদা OAuth সম্মতি দেন |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*টেক্সট বিকল্প:* ব্যবহারকারী ক্লায়েন্ট অ্যাপে সাইন ইন করেন, যেটি
অনুরোধটি হোস্ট করা এজেন্টে পাঠায়। এজেন্ট নিজের টোকেন এবং
অনুরোধের কল ID দিয়ে toolbox-কে কল করে। toolbox টুলটির সংযোগ খুঁজে বের করে,
ওই ব্যবহারকারীর জন্য একটি delegated token পায় এবং downstream টুলে কল করে। টুলটি ফেরত দেয়
শুধু সেই তথ্য, যা ব্যবহারকারী দেখতে পারেন।

এই নিয়মগুলো মনে রাখুন:

- হোস্ট করা-এজেন্ট ইন্টিগ্রেশনগুলো অনুরোধের কল ID toolbox-এ পাঠায়
  আপনার (ওই `x-agent-foundry-call-id` হেডারের জন্য)। এটি কখনো হার্ড-কোড করবেন না বা অন্য অনুরোধেরটি পুনর্ব্যবহার করবেন না
  ।
- [OpenAPI টুল OAuth পরিচয় পাসথ্রু সমর্থন করে না](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox-এর মধ্যেও। এগুলোর জন্য anonymous, key-based অথবা managed identity
  প্রমাণীকরণ ব্যবহার করুন।
- দুই ভিন্ন ব্যবহারকারী দিয়ে পরীক্ষা করুন এবং নিশ্চিত করুন, প্রত্যেকে শুধু নিজের তথ্যই দেখতে পান।
  টোকেন বা সম্মতি-লিংক লগ করবেন না।

ধারণাগুলোর জন্য দেখুন
[ব্যবকারী প্রতিনিধি-অনুমোদনের বিকল্প](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
এবং
[এজেন্টকে toolbox-এর সঙ্গে সংযুক্ত করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## প্রিভিউ বৈশিষ্ট্য

এই toolbox বৈশিষ্ট্যগুলো **প্রিভিউতে**. রয়েছে। এগুলো বদলে যেতে পারে, এবং সব অঞ্চলে
উপলভ্য নাও হতে পারে:

- **দক্ষতা** (**প্রিভিউ**):
  [দক্ষতা](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **পরিচালিত সংযোগকারী** (**প্রিভিউ**): দ্বারা চালিত পরিচালিত MCP সার্ভার
  [সংযোগকারীর নেমস্পেস](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **দীর্ঘ-চলমান কাজ** (**প্রিভিউ**):
  [দীর্ঘ-চলমান কার্যক্রম](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn এই বৈশিষ্ট্যটিকে MCP specification-এর সঙ্গে যুক্ত করেছে `2025-11-25`. এই কোর্সে
  এটির বিরুদ্ধে পরীক্ষা করা হয়নি `2026-07-28`; দেখুন
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** প্রমাণীকরণ (**প্রিভিউ**): দেখুন
  [ব্যবহারকারীর হয়ে সাইন ইন করুন](#sign-in-on-the-users-behalf).

নমুনাগুলো কোনো প্রিভিউ বৈশিষ্ট্যের ওপর নির্ভর করে না।

## নমুনাগুলো চালান

1. অন্তত একটি টুলসহ একটি টুলবক্স তৈরি করুন বা আগে থেকে থাকা একটি ব্যবহার করুন। অনুমোদন যাচাইটি
   কাজ করে দেখতে, একটি টুলকে `require_approval=always`। অনুসরণ করুন
   [টুলবক্সের এন্ডপয়েন্ট সংগ্রহ করুন](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   পাঠ ৩.১৬-এ।
2. অনুসরণ করুন [Python README](python/README.md) অথবা
   [.NET README](dotnet/README.md) সেট আপ করতে `.env`, এজেন্ট চালু করুন এবং চালান
   কলারটি।
3. অনুমোদন টুলের প্রয়োজন এমন একটি প্রশ্ন করুন। উত্তর দিন `n` প্রথমে এবং নিশ্চিত করুন যে
   টুলটি চলে না। এরপর আবার প্রশ্ন করুন এবং উত্তর দিন `y`.
4. অফলাইন পরীক্ষাগুলো চালান। এগুলো Azure ছাড়াই অনুমোদনের নিয়মগুলো যাচাই করে।

## অন্যান্য ভাষা

Microsoft কেবল **Python এবং .NET** -এর জন্যই টুলবক্স ইন্টিগ্রেশন রক্ষণাবেক্ষণ করে, তাই এই
পাঠে TypeScript, Java বা Rust-এর নমুনা নেই। অন্য কোনো ভাষায়
একটি সাধারণ MCP Streamable HTTP ক্লায়েন্ট, নিজস্ব Entra সাইন-ইন
`https://ai.azure.com/.default`এর জন্য এবং হোস্টেড-এজেন্টের নিজস্ব বাস্তবায়ন
রানটাইম চুক্তি
([হোস্টেড এজেন্টসহ একটি টুলবক্স ব্যবহার করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
অন্যান্য ভাষার নমুনাগুলো তৈরির পরিকল্পনা আছে। সেগুলো পরীক্ষা করার অপেক্ষায় রয়েছে
MCP specification-এর বিরুদ্ধে `2026-07-28`; অগ্রগতি দেখুন
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## কাজ শেষ হলে পরিষ্কার করুন

আপনার তৈরি করা জিনিসগুলো মুছে ফেলুন, যাতে সেগুলোর জন্য আর অর্থ খরচ না হয়। ব্যবহার করুন
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` ১.২৫ বা তার পরের সংস্করণ, সঙ্গে `microsoft.foundry` এক্সটেনশন):

1. স্থানীয় এজেন্ট বন্ধ করুন (Ctrl+C) এবং আপনার `.env`
   ফাইলটি মুছে ফেলুন। Python হোস্ট চালিয়ে থাকলে, এর স্থানীয় স্টেট ফোল্ডারটিও মুছে ফেলতে পারেন
   (`~/.agentserver/state_stores`, অথবা `AGENTSERVER_STATE_ROOT`).
2. টুলবক্সটি মুছে ফেলুন। এরপর এর এন্ডপয়েন্ট আর কাজ করবে না:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   টুলবক্সটি যদি আপনার `azure.yaml`, `azd deploy --all`
   -এ ঘোষিত থাকে, তাহলে সেটি আবার তৈরি হবে; এটি সেখান থেকেও সরিয়ে দিন `azure.yaml` ।
3. শুধু এই পাঠের জন্য তৈরি করা যেকোনো সংযোগ মুছে ফেলুন:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. যদি `azd` এই পাঠের জন্য Foundry প্রজেক্ট তৈরি করে থাকেন, তাহলে চালান `azd down` সেই ফোল্ডার থেকে। এটি প্রজেক্টের রিসোর্স গ্রুপ এবং
   সেখানকার সবকিছু স্থায়ীভাবে মুছে ফেলবে, তাই শেয়ার করা কোনো প্রজেক্টে এটি চালাবেন না। আপনি যদি
   নির্বাচন করে থাকেন
   একটি **আগে থেকে থাকা** প্রজেক্ট, `azd down` প্রজেক্টটি ও তার রিসোর্স গ্রুপ
   এবং আপনার মোতায়েন করা যেকোনো হোস্টেড এজেন্ট অপরিবর্তিত রাখে; আর প্রয়োজন নেই এমনগুলো আলাদাভাবে মুছে ফেলুন
   আলাদাভাবে (উদাহরণস্বরূপ, Foundry পোর্টালে).
5. এই পাঠের জন্য আলাদা একটি রিসোর্স গ্রুপ তৈরি করে থাকলে, আপনি সেটি
   এর পরিবর্তে Azure পোর্টাল থেকে মুছে ফেলতে পারেন।

দেখুন [রিসোর্স পরিষ্কার করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## সমস্যা সমাধান

| লক্ষণ | যা যাচাই করবেন |
| --- | --- |
| সেটিং অনুপস্থিত থাকার ত্রুটিতে এজেন্ট বন্ধ হয়ে যায় | কপি করুন `.env.example` এতে `.env` এবং প্রতিটি মান পূরণ করুন। |
| টুলবক্স থেকে HTTP 401 বা 403 | আবার সাইন ইন করুন `az login`, এবং প্রজেক্টে আপনার ভূমিকা যাচাই করুন। দেখুন [টুলবক্সে এজেন্টকে প্রমাণীকরণ করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| এজেন্ট চালু হয়, কিন্তু কোনো টুল থাকে না | যাচাই করুন `TOOLBOX_NAME` এবং ডিফল্ট সংস্করণে টুল আছে কি না। দেখুন [সংযোগের সমস্যা সমাধান করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| কোনো অনুমোদনের প্রম্পট দেখা যায় না | এজেন্ট যে সংস্করণটি ব্যবহার করে, সেখানে টুলটি চিহ্নিত করা নেই `require_approval=always` । সংস্করণটি যাচাই করুন, অথবা সেটিকে নির্দিষ্ট করে দিন। |
| অনুমোদনের উত্তর প্রত্যাখ্যাত হয় | কলারটি নতুন কথোপকথনে উত্তর দিয়েছে, অথবা স্টোরেজ বন্ধ ছিল। উত্তরটি পাঠান `previous_response_id` এবং সেট করবেন না `store` -এ `false`. |
| না জিজ্ঞেস করেই কলার প্রত্যাখ্যান করে | ইনপুট ইন্টারঅ্যাক্টিভ নয় (পাইপ করা বা CI)। কলারটি টার্মিনালে চালান। |
| অন্য কিছু | দেখুন [পাঠ ৩.১৬-এর সমস্যা সমাধান](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) এবং [সমস্যা সমাধান করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)। সহায়তার অনুরোধে কখনো টোকেন দেবেন না। |

## আপনার বোধগম্যতা যাচাই করুন

1. একটি টুলকে চিহ্নিত করা হয়েছে `require_approval=always`। অনুমোদনহীন কল কীভাবে আটকানো হয়?
   *আপনার কোড: কলার ব্যবহারকারীকে জিজ্ঞেস করে এবং কেবল স্পষ্ট সম্মতি পেলেই অনুমোদন দেয়।
   টুলবক্স এন্ডপয়েন্ট কলটি আটকায় না.*
2. আপনার কলার কোনো টার্মিনাল ছাড়া CI-তে চলে। অনুমোদন যাচাইয়ের কী করা উচিত?
   *কলটি প্রত্যাখ্যান করা.*
3. আপনি একটি টুলবক্সের ৩ নম্বর সংস্করণ তৈরি করেছেন, কিন্তু এজেন্টরা এখনও ২ নম্বর সংস্করণ ব্যবহার করছে। কেন?
   *৩ নম্বর সংস্করণটি ডিফল্ট হিসেবে উন্নীত করা হয়নি। এটিকে উন্নীত করুন, অথবা এজেন্টগুলোকে নির্দিষ্ট করে দিন
   ৩ নম্বর সংস্করণের ডেভেলপার এন্ডপয়েন্টে.*
4. টুল সার্চ কখন চালু করা উচিত? *যখন একটি টুলবক্সে অনেক টুল থাকে (Learn
   ১০–১৫টির বেশি ব্যবহারের পরামর্শ দেয়).*

## সারসংক্ষেপ এবং পরবর্তী পদক্ষেপ

আপনি এমন একটি হোস্টেড এজেন্ট চালিয়েছেন, যা Foundry টুলবক্স থেকে টুল পায়, এবং আপনি
নিজের কোডে একটি অনুমোদন যাচাই যোগ করেছেন, কারণ টুলবক্স নিজে এটি প্রয়োগ করে না
`require_approval`। আপনি সংস্করণ নির্দিষ্ট করা, বড় টুলবক্সে অনুসন্ধান করা
এবং ব্যবহারকারীর হয়ে সাইন ইন করাও দেখেছেন। মনে রাখবেন [পরিষ্কার করতে](#clean-up-when-you-finish),
তারপর ফিরে যান [Advanced Topics-এর সারসংক্ষেপে](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->