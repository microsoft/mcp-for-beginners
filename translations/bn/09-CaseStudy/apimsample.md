# কেস স্টাডি: API Management-এ REST API-কে MCP সার্ভার হিসেবে প্রকাশ করা

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** মধ্যবর্তী। **সময়:** অ্যাকাউন্ট সেটআপ এবং
ক্লাউড প্রভিশনিং বাদে ২০–৪০ মিনিট। আগে [ডকুমেন্টেশনের কেসটি সম্পূর্ণ করুন](./docs-mcp/README.md)
এবং প্রথমে [নিরাপত্তা](../02-Security/README.md) পর্যালোচনা করুন। নিচের বিনা খরচের অনুশীলনে
শুধু উদাহরণ দৃশ্যকল্পটি প্রয়োজন; ঐচ্ছিক পোর্টাল নির্দেশিকার জন্য
একটি Azure সাবস্ক্রিপশন, API Management ইনস্ট্যান্স, আমদানি করা REST
API, VS Code এবং Copilot অ্যাক্সেস প্রয়োজন। Azure রিসোর্সের জন্য চার্জ লাগতে পারে।

একটি API এন্ডপয়েন্ট হলো কোনো অপারেশনের ঠিকানা। গেটওয়ে API-এর সামনে থাকে এবং
অনুরোধে কনফিগার করা নিয়ম প্রয়োগ করে। একটি JSON Web Token (JWT) অনুমোদনের জন্য ব্যবহৃত
ক্লেইম বহন করতে পারে; রেট লিমিট নির্দিষ্ট সময়সীমায় অনুরোধের সংখ্যা সীমিত করে।

## শেখার উদ্দেশ্য

- ব্যাখ্যা করুন, কীভাবে গেটওয়ের মাধ্যমে একটি API অপারেশন MCP টুলে পরিণত হয়।
- শুধু-পঠনযোগ্য একটি অপারেশন বেছে নিন এবং এর অ্যাক্সেস ও রেট-লিমিটের প্রয়োজন শনাক্ত করুন।

Azure API Management API-গুলোর সামনে একটি গেটওয়ে স্থাপন করে। আপনার
কনফিগারেশন অনুযায়ী, এটি পরিচয়পত্র যাচাই করতে, অনুরোধের হার সীমিত করতে এবং
ব্যাকএন্ড এন্ডপয়েন্টে অনুরোধ পাঠাতে পারে। এটি আরও প্রদান করে
[AI gateway-এর সুবিধাসমূহ](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## MCP + Azure API Management কেন?

একটি MCP টুল বিদ্যমান API অপারেশন ব্যবহার করতে পারে। API Management নির্বাচিত
অপারেশনগুলোকে MCP সার্ভারের মাধ্যমে প্রকাশ করে এবং আপনার কনফিগার করা গেটওয়ে পলিসি প্রয়োগ করে।

## সংক্ষিপ্ত বিবরণ

এই কেসে নির্বাচিত API অপারেশনগুলোকে MCP টুল হিসেবে কীভাবে প্রকাশ করা যায় তা দেখা হয়েছে।

ঐচ্ছিক পোর্টাল কর্মপ্রবাহটি অনুসরণ করে
[API Management-এর নির্দেশনা](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
আপনার ডিপ্লয়মেন্টে লক্ষ্য রিভিশন সমর্থিত কি না, তা আলাদাভাবে পরীক্ষা করতে হবে।
Streamable HTTP এন্ডপয়েন্টে MCP 2026-07-28 সমর্থন যাচাই করতে,
একটি আধুনিক, কঠোর SDK ক্লায়েন্ট ব্যবহার করুন
পাঠাতে `server/discover`পরীক্ষা করতে `supportedVersions`এবং ব্যবহার করে দেখতে
`tools/list` এবং একটি শুধু-পঠনযোগ্য `tools/call`।
[ডকুমেন্টেশনের ক্লায়েন্ট](./docs-mcp/solution/python/README.md) দেখায়
ডিসকভারি সীমা; APIM ডিপ্লয়মেন্টে নিজস্ব প্রমাণীকরণ সেটআপও প্রয়োজন।

## মূল বৈশিষ্ট্য

- কোন অপারেশনগুলো টুল হিসেবে প্রকাশ করা হবে, তা বেছে নিন।
- সেই অপারেশনগুলোর জন্য রেট লিমিটের মতো পলিসি কনফিগার করুন।

## ডিপ্লয় না করেই অনুশীলন

একটি API-তে আছে বলে ধরুন `GET /orders/{id}` এবং `DELETE /orders/{id}`। প্রথম টুলের জন্য
শুধু-পঠনযোগ্য `GET` অপারেশনটি বেছে নিন। এর জন্য প্রয়োজনীয় অর্ডার আইডি,
কলকারীর প্রয়োজনীয় অনুমতি এবং অর্ডারটি
না থাকলে কী হওয়া উচিত, তা লিখে রাখুন। রেট লিমিট সক্ষমতা রক্ষা করে, কিন্তু অ্যাক্সেসের অনুমতি দেয় না;
সুস্পষ্ট ব্যবসায়িক প্রয়োজন ও অনুমোদন ছাড়া ডিলিট অপারেশন প্রকাশ করবেন না।

## ঐচ্ছিক: একটি API আমদানি করুন

আপনার API Management ইনস্ট্যান্সে কোনো API না থাকলে অনুসরণ করুন
[একটি ব্যাকএন্ড API আমদানি ও প্রকাশ করুন](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## ঐচ্ছিক: একটি API-কে MCP সার্ভার হিসেবে প্রকাশ করুন

API এন্ডপয়েন্টগুলো প্রকাশ করতে, চলুন এই ধাপগুলো অনুসরণ করি:

1. Azure Portal-এ যান এবং এই ঠিকানায় যান <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
আপনার API Management ইনস্ট্যান্সে যান।

1. বামদিকের মেনুতে APIs নির্বাচন করুন > MCP Servers > + Create new MCP Server।

1. API-তে, MCP সার্ভার হিসেবে প্রকাশ করার জন্য একটি REST API বেছে নিন।

1. টুল হিসেবে প্রকাশ করার জন্য এক বা একাধিক API অপারেশন বেছে নিন। আপনি সব অপারেশন বা শুধু নির্দিষ্ট অপারেশন বেছে নিতে পারেন।

    ![প্রকাশ করার পদ্ধতিগুলো বেছে নিন](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. নির্বাচন করুন **তৈরি করুন**.

1. মেনু বিকল্পে যান **APIs** এবং **MCP Servers**, তাহলে আপনি নিচেরটি দেখতে পাবেন:

    ![মূল প্যানেলে MCP Server দেখুন](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP সার্ভারটি তৈরি হয়েছে এবং API অপারেশনগুলো টুল হিসেবে প্রকাশ করা হয়েছে। MCP Servers প্যানে MCP সার্ভারটি তালিকাভুক্ত আছে। URL কলামে MCP সার্ভারের এন্ডপয়েন্ট দেখানো হয়, যেটি আপনি পরীক্ষা করতে বা ক্লায়েন্ট অ্যাপ্লিকেশনের ভেতরে কল করতে পারেন।

## ঐচ্ছিক: পলিসি কনফিগার করুন

পলিসি হলো XML নিয়ম, যা অনুরোধে প্রয়োগ করা হয়। নিচের উদাহরণে কল সীমিত করা হয়েছে
ক্লায়েন্ট IP ঠিকানা অনুযায়ী। রেট লিমিট প্রমাণীকরণ বা অনুমোদনের বিকল্প নয়।

আপনার MCP Server-এ কীভাবে রেট লিমিট পলিসি সেট আপ করবেন, তা এখানে দেখানো হয়েছে:

1. পোর্টালে, APIs-এর অধীনে নির্বাচন করুন **MCP Servers**.

1. আপনার তৈরি করা MCP সার্ভারটি নির্বাচন করুন।

1. বামদিকের মেনুতে, MCP-এর অধীনে নির্বাচন করুন **Policies**.

1. পলিসি এডিটরে MCP সার্ভারের টুলগুলোতে প্রয়োগ করতে চান এমন পলিসি যোগ করুন বা সম্পাদনা করুন। পলিসিগুলো XML ফরম্যাটে সংজ্ঞায়িত করা হয়। উদাহরণস্বরূপ, MCP সার্ভারের টুলে কল সীমিত করার জন্য একটি পলিসি যোগ করতে পারেন (এই উদাহরণে, প্রতি ক্লায়েন্ট IP ঠিকানায় ৩০ সেকেন্ডে ৫টি কল)। নিচের XML দিয়ে রেট লিমিট কার্যকর হবে:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    পলিসি এডিটরের একটি ছবি এখানে দেওয়া হলো:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## নিজে চেষ্টা করে দেখুন

আমাদের MCP Server প্রত্যাশামতো কাজ করছে কি না, তা নিশ্চিত করা যাক।

> [!NOTE]
> Azure API Management বর্তমানে এই সার্ভারকে Streamable
> HTTP `/mcp` এন্ডপয়েন্টের মাধ্যমে প্রকাশ করে। পুরোনো HTTP+SSE `/sse` ট্রান্সপোর্টটি অবচিত এবং
> শুধু পুরোনো ক্লায়েন্টের সঙ্গেই ব্যবহার করা উচিত।

VS Code with GitHub Copilot হলো হোস্ট অ্যাপ্লিকেশন; এটি প্রতিটি কনফিগার করা সার্ভারের জন্য একটি MCP ক্লায়েন্ট তৈরি করে। নেটিভ সেটআপের জন্য ব্যবহার করুন
এবং সংরক্ষণ করুন **MCP: Add Server** এবং সার্ভারটিকে
সংরক্ষণ করুন **Copilot Global-এ** অথবা, বিকল্পটি থাকলে, ওয়ার্কস্পেসের রুটে `.mcp.json`.
এই নেটিভ গন্তব্যগুলো `mcpServers` স্কিমা ব্যবহার করে:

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

ব্যবহার করবেন না `.vscode/mcp.json` নতুন Copilot সেটআপের জন্য। সেই এডিটর-পরিচালিত ফাইলটি
ব্যবহার করে `servers` অবচিত Local হানেসের স্কিমা। দেখুন
[VS Code-এর MCP কনফিগারেশন নির্দেশিকা](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
বর্তমান গন্তব্য এবং সামঞ্জস্যের বিবরণের জন্য।

আপনার APIM প্রোডাক্টে সাবস্ক্রিপশন কী প্রয়োজন হলে, কনফিগার করুন
**Ocp-Apim-Subscription-Key**. এই APIM-নির্দিষ্ট অ্যাক্সেস ব্যবস্থা কোনো
OAuth bearer token নয়। কী-টি `Bearer` প্রিফিক্স ছাড়া দিন এবং
শেয়ার করা কনফিগারেশন ফাইলে সংরক্ষণ করবেন না। নেটিভ কনফিগারেশনে একটি
এনভায়রনমেন্ট ভেরিয়েবল উল্লেখ করা যায়:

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

সেট করুন `APIM_KEY` Copilot হোস্টের জন্য উপলভ্য এনভায়রনমেন্টে।
OAuth-সুরক্ষিত MCP ডিপ্লয়মেন্টের জন্য অনুসরণ করুন
[APIM-এর MCP নিরাপত্তা নির্দেশিকা](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
এবং [বর্তমান MCP অনুমোদন স্পেসিফিকেশন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
সাবস্ক্রিপশন কী ব্যবহারকারীর অনুমোদনের বিকল্প নয়।

লিঙ্ক করা APIM স্ক্রিনশটগুলোতে আগের এডিটর-পরিচালিত সেটআপ দেখানো হয়েছে এবং সেগুলো বর্তমান Copilot UI-এর সঙ্গে
মিলতে নাও পারে। এই পাঠে VS Code UI-এর ধাপ এবং রিমোট এন্ডপয়েন্ট
পরীক্ষা করা হয়নি।

### Agent mode ব্যবহার করুন

নেটিভ Copilot গন্তব্যের মাধ্যমে সার্ভার যোগ করার পর Agent mode খুলুন
এবং দেখুন এর টুলগুলো তালিকাভুক্ত আছে কি না। বর্তমান UI লিঙ্ক করা স্ক্রিনশটগুলোর
থেকে আলাদা হতে পারে; সেগুলোতে আগের সেটআপ প্রক্রিয়া দেখানো হয়েছে।

এখানে দেখানো মতো একটি Tools আইকন থাকা উচিত, যেখানে আপনার সার্ভার থেকে প্রকাশিত টুলগুলো তালিকাভুক্ত থাকবে:

![সার্ভারের টুলগুলো](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Tools আইকনে ক্লিক করলে নিচের মতো টুলের একটি তালিকা দেখতে পাবেন:

    ![টুলগুলো](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. টুলটি চালু করতে চ্যাটে একটি প্রম্পট লিখুন। উদাহরণস্বরূপ, অর্ডার সম্পর্কে তথ্য পাওয়ার কোনো টুল বেছে নিলে, আপনি এজেন্টকে একটি অর্ডার সম্পর্কে জিজ্ঞাসা করতে পারেন। এখানে একটি উদাহরণ প্রম্পট দেওয়া হলো:

    ```text
    get information from order 2
    ```

    এখন একটি টুল আইকন দেখানো হবে, যেখানে টুলটি চালানোর অনুমতি চাওয়া হবে। চালিয়ে যেতে নির্বাচন করুন; এরপর আপনি নিচের মতো আউটপুট দেখতে পাবেন:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## যাচাই ও সমস্যা সমাধান

শুধু-পঠনযোগ্য অর্ডার টুলের ক্ষেত্রে, আশা করা যায় যে কলকারী যে অর্ডারটি পড়ার
অনুমতিপ্রাপ্ত, তার জন্য একটি প্রতিক্রিয়া পাওয়া যাবে; অর্ডারটি না থাকলে স্পষ্ট ত্রুটি দেখাবে। সঠিক প্রতিক্রিয়া
ব্যাকএন্ডের ওপর নির্ভর করে; উদাহরণে দেওয়া অর্ডার আইডি বিদ্যমান থাকবে, এমন নিশ্চয়তা নেই।
VS Code-এ সার্ভারটি তালিকাভুক্ত না থাকলে, URL এবং কনফিগারেশন মিলিয়ে দেখুন
[VS Code-এর MCP কনফিগারেশন নির্দেশিকার সঙ্গে](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
অনুরোধ প্রত্যাখ্যাত হলে, APIM সাবস্ক্রিপশন এবং অনুমোদন পলিসি পরীক্ষা করুন;
সোর্স-কন্ট্রোল করা ফাইলে কখনো কী পেস্ট করবেন না। ডিসকভারি ব্যর্থ হলে,
HTTP
এন্ডপয়েন্ট বর্তমান ধরে না নিয়ে ডিপ্লয় করা গেটওয়ের সমর্থিত প্রোটোকল সংস্করণ যাচাই করুন।

## সারাংশ

গেটওয়ে নির্বাচিত API অপারেশনগুলোকে টুল হিসেবে প্রকাশ করে এবং কনফিগার করা
পলিসি প্রয়োগ করে। নির্বাচন, অনুমোদন এবং রেট লিমিটিং পৃথক সিদ্ধান্ত।
এই অনুশীলনের জন্য তৈরি করা রিসোর্সের আর প্রয়োজন না হলে,
আপনার প্রতিষ্ঠানের পরিষ্কারকরণ ও ডেটা সংরক্ষণ নীতি অনুসরণ করে সেগুলো সরিয়ে ফেলুন।


## তথ্যসূত্র

আরও জানতে এখানে দেখুন:

- [Azure API Management ও MCP বিষয়ক টিউটোরিয়াল](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python নমুনা: Azure API Management ব্যবহার করে রিমোট MCP সার্ভার সুরক্ষিত করা (পরীক্ষামূলক)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP ক্লায়েন্ট অনুমোদন ল্যাব](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [API আমদানি ও পরিচালনার জন্য VS Code-এর Azure API Management এক্সটেনশন ব্যবহার করুন](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center-এ রিমোট MCP সার্ভার নিবন্ধন ও খুঁজে বের করুন](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) দারুণ রিপোজিটরি, যেখানে Azure API Management-এর অনেক AI সক্ষমতা দেখানো হয়েছে
- [AI Gateway কর্মশালা](https://azure-samples.github.io/AI-Gateway/)  এতে Azure Portal ব্যবহার করা কর্মশালা রয়েছে, যা AI সক্ষমতা মূল্যায়ন শুরু করার একটি দারুণ উপায়।

## এরপর কী

- আগের ঐচ্ছিক কেস: [Azure DevOps এবং YouTube](./UpdateADOItemsFromYT.md)
- পরের ঐচ্ছিক কেস: [সামাজিক মাধ্যমে প্রকাশনা](./publora-social-publishing.md)
- ফিরে যান: [কেস স্টাডির সারসংক্ষেপ](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->