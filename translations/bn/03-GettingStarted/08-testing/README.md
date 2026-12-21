# পরীক্ষা ও ডিবাগিং

এই পাঠে লক্ষ্যবস্তু হলো [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** মধ্যবর্তী। **পরিকল্পিত সময়:** সেটআপ বাদে ৪৫–৯০ মিনিট।
**পূর্বশর্ত:** [Inspector](../13-mcp-inspector/README.md) এবং নিরাপত্তা
পর্যায়ে বর্ণিত [শেখার পথে](../README.md#your-learning-path).

**পথপরিক্রমা:**
[আগের: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[পরের: ডেপ্লয়মেন্ট](../09-deployment/README.md).

আপনার MCP সার্ভার পরীক্ষা শুরু করার আগে, ডিবাগিংয়ের জন্য উপলভ্য সরঞ্জাম ও উত্তম পদ্ধতিগুলো বোঝা জরুরি। কার্যকর পরীক্ষা নিশ্চিত করে যে আপনার সার্ভার প্রত্যাশামতো আচরণ করছে এবং দ্রুত সমস্যা শনাক্ত ও সমাধান করতে সাহায্য করে। নিচের অংশে আপনার MCP বাস্তবায়ন যাচাই করার সুপারিশকৃত পদ্ধতিগুলো তুলে ধরা হয়েছে।

## সংক্ষিপ্ত বিবরণ

এই পাঠে সঠিক পরীক্ষাপদ্ধতি এবং সবচেয়ে কার্যকর পরীক্ষার সরঞ্জাম নির্বাচন করার উপায় আলোচনা করা হয়েছে।

পিন করা [আপস্ট্রিম গেট](../../.github/conformance/README.md) এখন পরীক্ষা করে
উভয় ভূমিকাই: সার্ভারের জন্য ৩৭টি আবশ্যিক পরিস্থিতি এবং Python SDK ক্লায়েন্টের জন্য ৩২টি আবশ্যিক
পরিস্থিতি, নেতিবাচক নিয়ন্ত্রণ এবং সংরক্ষিত ওয়্যার প্রমাণসহ। পাস করা
বেসলাইন-সচেতন সার্ভার জবেও পরিচিত ব্যর্থতাগুলো দেখানো হয়; এটি পরিষ্কার
কনফরম্যান্স পাস নয়। ক্লায়েন্ট গেটে ব্যর্থতার কোনো বেসলাইন নেই, এবং এর নথিভুক্ত
লেগ্যাসি-মক ব্যতিক্রম জুলাইয়ের ওয়্যার প্রমাণ নয়।

## শেখার উদ্দেশ্য

এই পাঠ শেষে আপনি পারবেন:

- পরীক্ষার বিভিন্ন পদ্ধতি বর্ণনা করতে।
- আপনার কোড কার্যকরভাবে পরীক্ষা করতে বিভিন্ন সরঞ্জাম ব্যবহার করতে।


## MCP সার্ভার পরীক্ষা

MCP আপনার সার্ভার পরীক্ষা ও ডিবাগ করতে সহায়ক সরঞ্জাম দেয়:

- **MCP Inspector**: একটি কমান্ড-লাইন সরঞ্জাম, যা CLI সরঞ্জাম এবং ভিজ্যুয়াল সরঞ্জাম—উভয়ভাবেই চালানো যায়।
- **ম্যানুয়াল পরীক্ষা**: ওয়েব অনুরোধ পাঠাতে curl-এর মতো সরঞ্জাম ব্যবহার করতে পারেন, তবে HTTP চালাতে সক্ষম যেকোনো সরঞ্জামই চলবে।
- **ইউনিট পরীক্ষা**: সার্ভার ও ক্লায়েন্ট—উভয়ের বৈশিষ্ট্য পরীক্ষা করতে আপনার পছন্দের টেস্টিং ফ্রেমওয়ার্ক ব্যবহার করা যায়।

### MCP Inspector ব্যবহার

Inspector Node.js দিয়ে তৈরি। `npx` কমান্ডটি একটি প্যাকেজ ডাউনলোড করতে পারে
যদি সেটি আগে থেকে স্থানীয়ভাবে উপলভ্য না থাকে; npm ডাউনলোড করা প্যাকেজ ক্যাশ করতে পারে।

এই [MCP Inspector](https://github.com/modelcontextprotocol/inspector) আপনাকে সাহায্য করে:

- **সার্ভারের সক্ষমতা আবিষ্কার**: উপলভ্য রিসোর্স, টুল ও প্রম্পট স্বয়ংক্রিয়ভাবে শনাক্ত করা
- **টুলের কার্যসম্পাদন পরীক্ষা**: বিভিন্ন প্যারামিটার দিয়ে চেষ্টা করা এবং তাৎক্ষণিকভাবে প্রতিক্রিয়া দেখা
- **সার্ভারের মেটাডেটা দেখা**: সার্ভারের তথ্য, স্কিমা ও কনফিগারেশন পরীক্ষা করা

তৈরি করুন [TypeScript-এর প্রথম সার্ভার](../01-first-server/solution/typescript/README.md)
এবং এর ডিরেক্টরি থেকে নিচের কমান্ডটি চালান:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

কমান্ডটি Inspector এবং নির্বাচিত স্থানীয় সার্ভার চালু করে। দেখানো
লিংকটি অনুসরণ করে ওয়েব ইন্টারফেসে যান, আধুনিক প্রোটোকল যুগ নির্বাচন করুন এবং
সার্ভারের টুল, রিসোর্স ও প্রম্পট পরিদর্শন করতে সংযোগ করুন।

নিচের ছবিতে স্থানীয় সার্ভারের সঙ্গে সংযোগ করার আগের Inspector 0.10.2 দেখানো হয়েছে;
বর্তমান ইন্টারফেসটি ভিন্ন হতে পারে।

![সংযোগবিহীন Node stdio সার্ভার দেখানো Inspector-এর পুরোনো সংস্করণ।](../../../../translated_images/bn/connect.141db0b2bd05f096.webp)

আপনি এই টুলটি CLI মোডেও চালাতে পারেন; সে ক্ষেত্রে যোগ করুন `--cli` অ্যাট্রিবিউটটি। এখানে “CLI” মোডে টুল চালিয়ে সার্ভারের সব টুলের তালিকা দেখানোর একটি উদাহরণ দেওয়া হলো:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

যদি আপনার npm রেজিস্ট্রিতে Inspector 2.18.0 না পাওয়া যায়, তাহলে ব্যবহার করুন
[সোর্স থেকে বিল্ড করার নির্দেশনা](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
শুধু CLI ব্যবহারের বিকল্প হিসেবে।

### ম্যানুয়াল পরীক্ষা

সার্ভারের সক্ষমতা পরীক্ষা করতে Inspector চালানোর পাশাপাশি, curl-এর মতো HTTP ব্যবহার করতে সক্ষম ক্লায়েন্ট চালানোও একই ধরনের আরেকটি পদ্ধতি।

আধুনিক HTTP অনুরোধগুলো পরস্পর-স্বাধীন। কোনো ইনিশিয়ালাইজেশন হ্যান্ডশেক বা
প্রোটোকল সেশন ID নেই। চালু করুন [মৌলিক অথেনটিকেশনসহ TypeScript সার্ভার](../11-simple-auth/code/basic/typescript/README.md)
এ `http://127.0.0.1:8000/mcp`, সেট করে `MCP_TOKEN` স্থানীয়ভাবে তৈরি করা
গোপন মানটি উভয় শেলে। নিচের Bash উদাহরণে curl ব্যবহার করা হয়েছে; PowerShell-এ
ব্যবহার করুন `curl.exe` এবং সংশ্লিষ্ট পরিবেশ-ভেরিয়েবল সিনট্যাক্স।

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

সফল ওয়্যার ফলাফলে থাকে `resultType: "complete"`। আবিষ্কার ও তালিকাতেও
ক্যাশ মেটাডেটা থাকে, যেমন `ttlMs` এবং `cacheScope`। Inspector ও SDK-এর
সুবিধাজনক মেথডগুলো এই ফিল্ডগুলো স্বাভাবিকীকরণ করে বাদ দিতে পারে:
ওয়্যার কন্ট্র্যাক্ট যাচাই করার সময় কাঁচা প্রতিক্রিয়া পরীক্ষা করুন। অসমর্থিত রিভিশনে ত্রুটি
`-32022`ফিরিয়ে দেয়। পরিচয়পত্র না থাকলে HTTP 401 ফেরত আসে; প্রত্যাখ্যাত Host ও Origin
ফেরত দেয় 403। নমুনাটিতে স্বতন্ত্র GET স্ট্রিম নেই।

ব্যবহার করুন [স্বয়ংক্রিয় JS/TS প্রোটোকল স্যুট](../tests/javascript/README.md) এই কন্ট্র্যাক্টগুলো
ক্লাউড পরিচয়পত্র ছাড়াই পুনরুৎপাদনযোগ্যভাবে পরীক্ষা করতে।

### ইউনিট পরীক্ষা

আপনার টুল ও রিসোর্সের জন্য ইউনিট পরীক্ষা তৈরি করুন, যাতে সেগুলো প্রত্যাশামতো কাজ করছে তা নিশ্চিত করা যায়। নিচে পরীক্ষার কোডের একটি উদাহরণ দেওয়া হলো।
ইনস্টল করুন [শেয়ার করা Python পরীক্ষার প্রয়োজনীয় প্যাকেজগুলো](../tests/python/README.md),
এই উদাহরণটি সংরক্ষণ করুন `test_example.py`এবং একই পরিবেশে এটি চালান:

```sh
python -m pytest -q test_example.py
```

পাস করা রান হলে একটি পরীক্ষা দেখায়।

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

উপরের কোডটি যা করে:

- pytest ফ্রেমওয়ার্ক ব্যবহার করে, যা ফাংশন হিসেবে পরীক্ষা তৈরি করতে এবং assert স্টেটমেন্ট ব্যবহার করতে দেয়।
- একটি MCP সার্ভার তৈরি করে, যার মধ্যে একটি `add` টুল রয়েছে।
- ব্যবহার করে `assert` স্টেটমেন্ট, নির্দিষ্ট শর্ত পূরণ হয়েছে কি না তা যাচাই করতে।

আরও উদাহরণের জন্য দেখুন [Python SDK-এর তালিকা-মেথড পরীক্ষা](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

উপরের ফাইলটি ব্যবহার করে, সক্ষমতাগুলো প্রত্যাশামতো তৈরি হচ্ছে কি না নিশ্চিত করতে নিজের সার্ভার পরীক্ষা করতে পারেন।

সব প্রধান SDK-তে একই ধরনের পরীক্ষা-সংক্রান্ত অংশ আছে, তাই আপনার নির্বাচিত রানটাইম অনুযায়ী মানিয়ে নিতে পারেন।

### তিনটি সরঞ্জাম, তিনটি প্রশ্ন

একটি সরঞ্জামে সবুজ ফলাফল অন্য সরঞ্জামের প্রশ্নের উত্তর দেয় না:

| প্রমাণ | যে প্রশ্নের উত্তর দেয় | যা প্রমাণ করে না |
| --- | --- | --- |
| Inspector 2.18.0-এ একটি সফল কল | এই ক্লায়েন্ট কি সার্ভারের সঙ্গে যোগাযোগ করে একবার ফলাফল পেতে পারে? | কোন প্রোটোকল রিভিশন চলেছে, বা সার্ভার ভুল ইনপুট কীভাবে সামলায় |
| একটি প্যাকেজ পুনরুদ্ধার | পিন করা SDK সংস্করণটি কি ইনস্টল হয়েছে? | কোডটি আধুনিক API ব্যবহার করে বা সমঝোতা করে কি না `2026-07-28` |
| আপস্ট্রিম কনফরম্যান্সের একটি পাস করা পরিস্থিতি | সার্ভার কি নির্দিষ্ট একটি স্পেসিফিকেশনের শর্ত পূরণ করে? | আপনার টুলগুলো সঠিক কি না, বা চালানো হয়নি এমন পরিস্থিতিগুলো পাস করবে কি না |

এই রিপোজিটরি CI-তে পিন করা আপস্ট্রিম কনফরম্যান্স গেট চালায়।
[কনফরম্যান্স গেট নির্দেশিকা](../../.github/conformance/README.md) সঠিক
প্যাকেজ সংস্করণ, কমিট ও পরিস্থিতিগুলোর নাম জানায়, এবং এতে ইচ্ছাকৃতভাবে ত্রুটিপূর্ণ একটি
সার্ভার আছে, যার কারণে জবটি অবশ্যই ব্যর্থ হতে হবে। নিজের CI-এর জন্য এটিকে আদর্শ হিসেবে ব্যবহার করুন:
স্যুটটি পিন করুন, কোন পরিস্থিতিগুলো চালানো হয়েছে তা নথিভুক্ত করুন এবং একটি নেতিবাচক ফিক্সচার রাখুন।

## আপনার বোঝাপড়া যাচাই করুন

অবৈধ টুল আর্গুমেন্ট পরীক্ষা করবেন কেন? এতে যাচাই হয় যে অবৈধ ইনপুটকে
সফল ফলাফল বলে ভুল না ধরে ত্রুটি তৈরি করা হয়।

## সারসংক্ষেপ

ইন্টার‌্যাক্টিভ অনুসন্ধানের জন্য Inspector, ওয়্যার-সংক্রান্ত বিশদ জানতে কাঁচা HTTP এবং
পুনরাবৃত্তিযোগ্য যাচাইয়ের জন্য স্বয়ংক্রিয় পরীক্ষা ব্যবহার করুন।

## নমুনা 

- [Java ক্যালকুলেটর](../samples/java/calculator/README.md)
- [.NET ক্যালকুলেটর](../samples/csharp/README.md)
- [JavaScript ক্যালকুলেটর](../samples/javascript/README.md)
- [TypeScript ক্যালকুলেটর](../samples/typescript/README.md)
- [Python ক্যালকুলেটর](../samples/python/README.md)

## অতিরিক্ত রিসোর্স

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## এরপর কী

- পরবর্তী: [ডেপ্লয়মেন্ট](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->