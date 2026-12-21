# চালানো যায় এমন উন্নত MCP উদাহরণ

এই নমুনাগুলো লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python ব্যবহার করুন **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, এবং
`azure-ai-ml` **1.35.2**, সম্পূর্ণ নির্দিষ্ট সংস্করণগুলোসহ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)। পরীক্ষা ব্যবহার করে `pytest` **9.2.0**.
বহু-রাউন্ড-ট্রিপ অনুরোধ (MRTR) সার্ভারকে ইনপুট চাইতে দেয়, তার আগে ক্লায়েন্ট
উত্তরটি পেয়ে একটি অপারেশন পুনরায় চেষ্টা করে।

অনুসরণ করুন [মডিউল সেটআপ](../README.md#run-and-validate) তৈরি ও সক্রিয় করতে
থেকে `05-AdvancedTopics`, চালান:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| উৎস | পাঠ | বাহ্যিক পরিষেবা |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) এবং [ক্লায়েন্ট](../../../../05-AdvancedTopics/samples/advanced_client.py) | কনটেক্সট হ্যান্ডল, রাউটিং, মিডিয়া, অগ্রগতি, রিসোর্স, প্রম্পট, MRTR | কোনোটিই নয়; সর্বজনীন কৃত্রিম ফিক্সচার |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | স্টেটলেস Streamable HTTP, Host/Origin যাচাই | কোনোটিই নয়; শুধু পাটিগণিত, স্থানীয় ও অননুমোদিত |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | সীমাবদ্ধ স্ট্রিম অ্যাডাপ্টার ও ক্লিনআপ | কোনোটিই নয়; একই প্রক্রিয়ার SDK কিউ |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling-এর জন্য সরাসরি প্রোভাইডার প্রতিস্থাপন | কনফিগার করা Foundry মডেল ডিপ্লয়মেন্ট |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | পর্যালোচিত Azure ML জব ও নিবন্ধিত মডেল টুল | কনফিগার করা ওয়ার্কস্পেস, জব ও মডেল |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | একই MCP প্রমাণের ভিত্তিতে দুই বিপরীতমুখী এজেন্ট এবং একজন বিচারক | ইনজেক্ট করা প্রোভাইডার ক্লায়েন্ট |
| [সার্চ সার্ভার](../../../../05-AdvancedTopics/web-search-mcp/server.py) | চারটি SerpAPI টুল | সরাসরি ব্যবহারের জন্য SerpAPI কী |
| [Foundry ব্রিজ](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | আধুনিক MCP-এর মাধ্যমে অনুমোদিত এজেন্ট ফাংশন কল | কনফিগার করা Foundry প্রজেক্ট |

পরীক্ষাগুলো অর্থপ্রদত্ত/ক্লাউড প্রোভাইডারগুলোকে তাদের সীমানায় মক করে, কখনোই প্রোডাকশন
ফলব্যাক হিসেবে নয়। স্থানীয় পরীক্ষাগুলো লাইভ Azure/Foundry, SerpAPI বা
বিতরণকৃত ব্রোকার পরীক্ষা করে না; সেগুলোর জন্য আগে থেকে প্রস্তুত রিসোর্স ও ক্রেডেনশিয়াল দরকার। কোনো
সফল স্থানীয় পরীক্ষাই ক্লাউড অনুমোদন বা সক্ষমতার দাবি নয়।

কনটেক্সট সার্ভারের পরিচয়-সংযোগটি চালু করা OS ব্যবহারকারীর পরিচয়ের সঙ্গে যুক্ত; এটি উপযুক্ত
শুধু স্থানীয় stdio-র জন্য। এটিকে শেয়ার করা HTTP পরিষেবা হিসেবে উন্মুক্ত করবেন না। ব্যবহার করুন
[OAuth উদাহরণ](../mcp-oauth2-demo/README.md) এবং
[নিরাপত্তা নির্দেশিকা](../mcp-security/README.md) সুরক্ষিত রিমোট রিসোর্সের জন্য।

অন্তর্নিহিত SDK API-গুলোর জন্য দেখুন
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry ফাংশন কলিং](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
এবং [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

ফিরে যান [মডিউল সূচিতে](../README.md) একটি পাঠ এবং তার অনুশীলন বেছে নিতে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->