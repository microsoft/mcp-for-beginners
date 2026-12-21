# Model Context Protocol-এর সঙ্গে Streamable HTTP (MCP)

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** শুরুর পর্যায়। **পরিকল্পিত সময়:** সেটআপ বাদে ৪৫–৯০ মিনিট।
**পূর্বশর্ত:** [stdio ট্রান্সপোর্ট](../05-stdio-server/README.md) এবং
HTTP সম্পর্কে প্রাথমিক পরিচিতি।

**পাঠক্রম:** [আগেরটি: stdio ট্রান্সপোর্ট](../05-stdio-server/README.md) |
[পরেরটি: MCP Inspector](../13-mcp-inspector/README.md).

এই পাঠে Streamable HTTP-এর মাধ্যমে স্ট্রিমিং পরিচয় করানো হয়েছে। স্থানীয় উদাহরণগুলোতে ব্যবহার করা হয়েছে
লুপব্যাকে HTTP; রিমোট ডেপ্লয়মেন্টে HTTPS এবং উপযুক্ত অনুমোদন
ও নেটওয়ার্ক নিয়ন্ত্রণ প্রয়োজন। আপনি ট্রান্সপোর্ট, অগ্রগতি বিজ্ঞপ্তি এবং
পুরোনো HTTP+SSE ট্রান্সপোর্ট থেকে স্থানান্তর নিয়ে জানবেন।

## আপনি যা শিখবেন

- ডেপ্লয়মেন্টের জন্য stdio ও Streamable HTTP-এর মধ্যে নির্বাচন করা।
- অনুরোধ-নির্দিষ্ট অগ্রগতি বিজ্ঞপ্তি ব্যাখ্যা করা।
- স্থানীয় HTTP উদাহরণ চালানো এবং রিমোট ডেপ্লয়মেন্টের জন্য প্রয়োজনীয় নিয়ন্ত্রণ শনাক্ত করা।

> [!NOTE]
> রিপোজিটরিতে থাকা সমাধানগুলো তৈরি করা হয়েছে **MCP Specification `2026-07-28`**.
> বর্তমান Streamable HTTP অনুরোধগুলো স্বয়ংসম্পূর্ণ
> POST অনুরোধ, যার সঙ্গে থাকে `MCP-Protocol-Version` এবং `Mcp-Method` হেডার, সঙ্গে
> `Mcp-Name` যেখানে প্রয়োজন। দেখুন
> [MCP-তে কী পরিবর্তন হয়েছে: 2026-07-28-এর Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> নতুন বাস্তবায়নে এই উদাহরণগুলো ব্যবহারের আগে।

## MCP-তে ট্রান্সপোর্ট ব্যবস্থা ও স্ট্রিমিং

এই অংশে MCP-তে উপলভ্য বিভিন্ন ট্রান্সপোর্ট ব্যবস্থা এবং ক্লায়েন্ট ও সার্ভারের মধ্যে রিয়েল-টাইম যোগাযোগে স্ট্রিমিং সক্ষম করার ক্ষেত্রে সেগুলোর ভূমিকা আলোচনা করা হয়েছে।

### ট্রান্সপোর্ট ব্যবস্থা কী?

ট্রান্সপোর্ট ব্যবস্থা নির্ধারণ করে ক্লায়েন্ট ও সার্ভারের মধ্যে কীভাবে ডেটা আদান-প্রদান হবে। বিভিন্ন পরিবেশ ও চাহিদা পূরণের জন্য MCP একাধিক ধরনের ট্রান্সপোর্ট সমর্থন করে:

- **stdio**: স্ট্যান্ডার্ড ইনপুট/আউটপুট; স্থানীয় ও CLI-ভিত্তিক টুলের জন্য উপযুক্ত। সহজ, তবে ওয়েব বা ক্লাউডের জন্য উপযুক্ত নয়।
- **HTTP+SSE**: পুরোনো রিমোট ট্রান্সপোর্ট, MCP-তে অবচিত `2025-03-26`
    এবং এর বদলে Streamable HTTP এসেছে। নতুন বাস্তবায়নে এটি ব্যবহার করবেন না।
- **Streamable HTTP**: আধুনিক HTTP-ভিত্তিক স্ট্রিমিং ট্রান্সপোর্ট; বিজ্ঞপ্তি এবং উন্নত স্কেলযোগ্যতা সমর্থন করে। অধিকাংশ প্রোডাকশন ও ক্লাউড পরিস্থিতিতে সুপারিশ করা হয়।

### তুলনামূলক সারণি

এই ট্রান্সপোর্ট ব্যবস্থাগুলোর পার্থক্য বুঝতে নিচের তুলনামূলক সারণিটি দেখুন:

| ট্রান্সপোর্ট | অবস্থা | বিজ্ঞপ্তি | সাধারণ ব্যবহার |
|---|---|---|---|
| stdio | বর্তমান | হ্যাঁ | স্থানীয় সাবপ্রসেস |
| HTTP+SSE | অবচিত | হ্যাঁ | পুরোনো রিমোট বাস্তবায়ন |
| Streamable HTTP | বর্তমান | হ্যাঁ | রিমোট ও ক্লাউড সার্ভার |

> **পরামর্শ:** সঠিক ট্রান্সপোর্ট নির্বাচন কর্মক্ষমতা, স্কেলযোগ্যতা এবং ব্যবহারকারীর অভিজ্ঞতায় প্রভাব ফেলে। **Streamable HTTP** আধুনিক, স্কেলযোগ্য ও ক্লাউড-উপযোগী অ্যাপ্লিকেশনের জন্য সুপারিশ করা হয়।

স্ট্যান্ডার্ড ট্রান্সপোর্ট হলো stdio এবং Streamable HTTP। HTTP+SSE কেবল
পুরোনো উদাহরণগুলোতেই দেখা যায়।

## স্ট্রিমিং: ধারণা ও প্রয়োজনীয়তা

কার্যকর রিয়েল-টাইম যোগাযোগব্যবস্থা বাস্তবায়নের জন্য স্ট্রিমিংয়ের মৌলিক ধারণা ও এর পেছনের উদ্দেশ্য বোঝা জরুরি।

**স্ট্রিমিং** নেটওয়ার্ক প্রোগ্রামিংয়ের এমন একটি কৌশল, যার মাধ্যমে সম্পূর্ণ প্রতিক্রিয়া তৈরি হওয়ার জন্য অপেক্ষা না করে ডেটা ছোট, পরিচালনাযোগ্য খণ্ডে বা ধারাবাহিক ইভেন্ট হিসেবে পাঠানো ও গ্রহণ করা যায়। এটি বিশেষভাবে উপযোগী:

- বড় ফাইল বা ডেটাসেটের ক্ষেত্রে।
- রিয়েল-টাইম আপডেটের ক্ষেত্রে (যেমন, চ্যাট, অগ্রগতি বার).
- দীর্ঘ সময় ধরে চলা গণনার ক্ষেত্রে, যেখানে ব্যবহারকারীকে অবগত রাখতে চান।

উচ্চ পর্যায়ে স্ট্রিমিং সম্পর্কে যা জানা দরকার:

- ডেটা ধাপে ধাপে পৌঁছায়, একবারে সব নয়।
- ডেটা আসার সঙ্গে সঙ্গে ক্লায়েন্ট তা প্রক্রিয়া করতে পারে।
- অনুভূত বিলম্ব কমায় এবং ব্যবহারকারীর অভিজ্ঞতা উন্নত করে।

### স্ট্রিমিং কেন ব্যবহার করবেন?

স্ট্রিমিং ব্যবহারের কারণগুলো হলো:

- ব্যবহারকারীরা শুধু শেষে নয়, সঙ্গে সঙ্গেই প্রতিক্রিয়া পান
- রিয়েল-টাইম অ্যাপ্লিকেশন ও দ্রুত সাড়াদানকারী UI সম্ভব করে
- নেটওয়ার্ক ও কম্পিউট সম্পদের আরও দক্ষ ব্যবহার

### উদাহরণ: বর্তমান MCP এবং সাধারণ HTTP স্ট্রিমিং

Python উদাহরণে বর্তমান MCP ব্যবহার করা হয়েছে। নিচের সংক্ষিপ্ত Java WebFlux তুলনাটি
সাধারণ HTTP, **MCP বাস্তবায়ন নয়**: এর GET এন্ডপয়েন্টে
ডিসকভারি, টুল বা অনুরোধের মেটাডেটা বাস্তবায়িত হয়নি। সম্পূর্ণ বর্তমান
Java MCP বাস্তবায়নের জন্য ব্যবহার করুন [সার্ভার ও ক্লায়েন্ট নির্দেশিকা](solution/java/README.md),
যা একটি `calculate` টুল কলের সময় অগ্রগতি জানায়।

#### Python

**সার্ভার (Python, অফিসিয়াল MCP HTTP অ্যাপ ব্যবহার করে):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**ক্লায়েন্ট (Python, অফিসিয়াল MCP ক্লায়েন্ট ব্যবহার করে):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

সার্ভারটি সম্পূর্ণ একটি টুল ফলাফল ফেরত দেওয়ার আগে তিনটি অগ্রগতি বিজ্ঞপ্তি পাঠায়।
SDK POST প্রতিক্রিয়া স্ট্রিম পরিচালনা করে এবং অগ্রগতির সঙ্গে সংশ্লিষ্ট করে
কলব্যাকের। কোনো `requests` বা FastAPI নির্ভরতা প্রয়োজন নেই।

#### Java

**সার্ভার (Java, Spring Boot এবং Server-Sent Events ব্যবহার করে):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**ক্লায়েন্ট (Java, Spring WebFlux WebClient ব্যবহার করে):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Java বাস্তবায়ন সংক্রান্ত নোট:**

- Spring Boot-এর রিঅ্যাক্টিভ স্ট্যাক ব্যবহার করে, যার সঙ্গে `Flux` স্ট্রিমিংয়ের জন্য
- `ServerSentEvent` ইভেন্টের ধরনসহ কাঠামোবদ্ধ ইভেন্ট স্ট্রিমিং দেয়
- `WebClient` দিয়ে `bodyToFlux()` রিঅ্যাক্টিভ স্ট্রিমিং গ্রহণ সম্ভব করে
- `delayElements()` ইভেন্টগুলোর মাঝখানে প্রক্রিয়াকরণের সময় অনুকরণ করে
- ইভেন্টের ধরন হতে পারে (`info`, `result`) যাতে ক্লায়েন্ট সেগুলো আরও ভালোভাবে পরিচালনা করতে পারে

### তুলনা: প্রচলিত স্ট্রিমিং বনাম MCP স্ট্রিমিং

প্রচলিত পদ্ধতিতে এবং MCP-তে স্ট্রিমিং যেভাবে কাজ করে, তার পার্থক্য এভাবে দেখানো যায়:

| বৈশিষ্ট্য                | প্রচলিত HTTP স্ট্রিমিং         | MCP স্ট্রিমিং (বিজ্ঞপ্তি)      |
|------------------------|-------------------------------|-------------------------------------|
| প্রধান প্রতিক্রিয়া          | খণ্ডিত                       | একটি, শেষে                      |
| অগ্রগতি আপডেট       | ডেটা খণ্ড হিসেবে পাঠানো হয়           | বিজ্ঞপ্তি হিসেবে পাঠানো হয়               |
| ক্লায়েন্টের প্রয়োজনীয়তা    | স্ট্রিম প্রক্রিয়া করতে হবে           | প্রতি-কলের SDK অগ্রগতি কলব্যাক      |
| ব্যবহারের ক্ষেত্র               | বড় ফাইল, AI টোকেন স্ট্রিম | অনুরোধ-নির্দিষ্ট অগ্রগতি             |

### সুপারিশ

Java `/calculate`
তুলনার মতো একটি সাধারণ HTTP এন্ডপয়েন্ট এবং MCP-এর মধ্যে নির্বাচন করুন
ক্লায়েন্টের চুক্তি অনুযায়ী। সাধারণ এন্ডপয়েন্ট সহজ ডেটা স্ট্রিমের জন্য উপযোগী হতে পারে; MCP অগ্রগতি বিজ্ঞপ্তি জানাতে সাহায্য করে
দীর্ঘস্থায়ী টুল কলের অবস্থা, আর চূড়ান্ত ফলাফলটি আলাদা রাখে।

## MCP-তে স্ট্রিমিং

MCP-তে চূড়ান্ত টুল প্রতিক্রিয়া একটি সম্পূর্ণ JSON-RPC ফলাফল হিসেবেই থাকে।
অনুরোধ চলার সময়, এর প্রতিক্রিয়া স্ট্রিমে বহন করা যায়
`notifications/progress` সেই অনুরোধের অগ্রগতি টোকেনের সঙ্গে সম্পর্কিত বার্তা।

### এটি যেভাবে কাজ করে

মূল ফলাফল এখনও একটি প্রতিক্রিয়া হিসেবেই পাঠানো হয়। তবে প্রক্রিয়াকরণের সময় আলাদা বার্তা হিসেবে বিজ্ঞপ্তি পাঠানো যায়, ফলে ক্লায়েন্টকে রিয়েল-টাইমে আপডেট করা সম্ভব। ক্লায়েন্টকে এসব বিজ্ঞপ্তি সামলাতে ও দেখাতে সক্ষম হতে হবে।

### অনুশীলন: অনুরোধ-নির্দিষ্ট অগ্রগতি গ্রহণ

চালু করুন [স্থানীয় Python সার্ভার](./solution/python/README.md)। এই ক্লায়েন্ট
রিপোজিটরিতে থাকা `process_files` টুলটি ব্যবহার করে, কোনো বাহ্যিক
হোস্ট করা পরিষেবা বর্তমান specification সমর্থন করে—এমন ধরে না নিয়ে। কোনো ডেটা লুপব্যাকের বাইরে যায় না।

CPython 3.13.17 ব্যবহার করে এবং ভার্চুয়াল এনভায়রনমেন্ট সক্রিয় করে SDK ইনস্টল করুন:

```sh
python -m pip install "mcp==2.3.0"
```

এটি এভাবে সংরক্ষণ করুন `progress_client.py` এবং চালান `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

ক্রমবর্ধমান তিনটি অগ্রগতি আপডেটের পর সম্পূর্ণ ফাইলের ফলাফল পাওয়ার কথা।
স্ক্রিপ্টটি যাচাই করে `is_error` কারণ HTTP সফল হলেও টুল ব্যর্থ হতে পারে।
অগ্রগতি এই POST প্রতিক্রিয়ারই অংশ; কোনো স্থায়ী প্রোটোকল সেশন,
স্বতন্ত্র GET স্ট্রিম বা সেশন শনাক্তকারী প্রয়োজন নেই।

## বিজ্ঞপ্তি কী?

আমরা “বিজ্ঞপ্তি” বলেছি—MCP-এর পরিপ্রেক্ষিতে এর অর্থ কী?

বিজ্ঞপ্তি হলো এমন একটি JSON-RPC বার্তা, যাতে `id` থাকে না এবং
এর কোনো প্রতিক্রিয়া পাওয়া যায় না। MCP অগ্রগতি, বাতিলকরণ এবং
অন্যান্য একমুখী ইভেন্টের জন্য বিজ্ঞপ্তি ব্যবহার করে।

MCP `2026-07-28` এ কোনো সূচনাকালীন হ্যান্ডশেক বা
`notifications/initialized`নেই। SDK প্রতিটি অপারেশনে অনুরোধের মেটাডেটা আলাদাভাবে পাঠায়
।

JSON বার্তা হিসেবে বিজ্ঞপ্তি দেখতে এমন হয়:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

শুরুর অনুরোধের মেটাডেটায় ক্লায়েন্ট অগ্রগতি টোকেন দেয়।
নিজে টোকেন তৈরি না করে SDK-এর অগ্রগতি কলব্যাক ব্যবহার করুন।
অগ্রগতি কোনো ব্যান্ডের বাইরের চ্যানেল নয়: এটি সক্রিয় অনুরোধের অংশ।
ডায়াগনস্টিকের জন্য stdio-এর ক্ষেত্রে stderr ব্যবহার করুন, অথবা
অবচিত প্রোটোকল Logging বৈশিষ্ট্যের বদলে OpenTelemetry-এর মতো কাঠামোবদ্ধ পর্যবেক্ষণ ব্যবহার করুন।

## MCP-তে বিজ্ঞপ্তি বাস্তবায়ন

MCP-তে বিজ্ঞপ্তি বাস্তবায়ন করতে, রিয়েল-টাইম আপডেট পরিচালনার জন্য সার্ভার ও ক্লায়েন্ট—উভয় দিকই সেট আপ করতে হবে। এতে দীর্ঘস্থায়ী কাজ চলাকালে আপনার অ্যাপ্লিকেশন ব্যবহারকারীদের তাৎক্ষণিক প্রতিক্রিয়া দিতে পারবে।

### সার্ভার-সাইড: বিজ্ঞপ্তি পাঠানো

চলুন, সার্ভার-সাইড থেকে শুরু করি। MCP-তে এমন টুল নির্ধারণ করা হয়, যেগুলো অনুরোধ প্রক্রিয়াকরণের সময় বিজ্ঞপ্তি পাঠাতে পারে। সার্ভার ক্লায়েন্টকে বার্তা পাঠাতে কনটেক্সট অবজেক্ট ব্যবহার করে (সাধারণত `ctx`) ।

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

এই `process_files` টুলটি ফাইল প্রক্রিয়াকরণের সময় অগ্রগতি জানায়।
`ctx.report_progress(...)` পাঠায় `notifications/progress`; এটি
অবচিত লগিং কলব্যাক ব্যবহার করে না।

অগ্রগতির জন্য HTTP প্রতিক্রিয়া স্ট্রিমিং চালু রাখুন, এবং টুল কল করার সময় একটি
`progress_callback` দিয়ে দিন। রিপোজিটরিতে থাকা সার্ভারটি এভাবে চলে:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

এই .NET উদাহরণে `ProcessFiles` টুলটিকে এই অ্যাট্রিবিউট দিয়ে চিহ্নিত করা হয়েছে `[McpServerTool]` এবং প্রতিটি ফাইল প্রক্রিয়া করার সময় ক্লায়েন্টকে তিনটি অগ্রগতি বিজ্ঞপ্তি পাঠায়। SDK স্বয়ংক্রিয়ভাবে `IProgress<ProgressNotificationValue>` প্যারামিটারটি সরবরাহ করে (এটি টুলের ইনপুট স্কিমায় দেখা যায় না); এবং প্রতিটি `progress.Report(...)` কল ক্লায়েন্টকে একটি `notifications/progress` বার্তা পাঠায়।

.NET MCP সার্ভারে বিজ্ঞপ্তি চালু করতে, Streamable HTTP ট্রান্সপোর্ট ব্যবহার করা নিশ্চিত করুন, যা আসে `ModelContextProtocol.AspNetCore` প্যাকেজ থেকে:

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### ক্লায়েন্ট-সাইড: বিজ্ঞপ্তি গ্রহণ

আসা মাত্র বিজ্ঞপ্তি প্রক্রিয়া ও দেখানোর জন্য ক্লায়েন্টকে একটি বার্তা হ্যান্ডলার বাস্তবায়ন করতে হবে।

#### Python

এতে [অনুশীলনের ক্লায়েন্ট](#exercise-consume-request-scoped-progress),
`show_progress` কলের অগ্রগতি পরিচালনা করে। স্পষ্ট wire discovery-এর মাধ্যমে
চালানোর আগে সার্ভারের সক্ষমতাগুলো স্থাপন করা হয় `call_tool`; SDK আপডেটগুলোকে সংশ্লিষ্ট করে
শুরুর অনুরোধের সঙ্গে।

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

এই .NET উদাহরণে, ক্লায়েন্ট একটি `IProgress<ProgressNotificationValue>`
হ্যান্ডলার দেয় `CallToolAsync`-কে। SDK অনুরোধের সঙ্গে অগ্রগতি টোকেন যুক্ত করে
এবং মিলে যাওয়া `notifications/progress` বার্তাগুলো সেই হ্যান্ডলারে পাঠায়।
কলব্যাকের সময়সূচি নির্ধারণে আউটপুট কখন দেখা যাবে তা প্রভাবিত হতে পারে। অন্য ধরনের বিজ্ঞপ্তির
জন্য, আপনি একটি হ্যান্ডলার নিবন্ধন করতে পারেন `client.RegisterNotificationHandler(...)`.

Streamable HTTP-এর ক্ষেত্রে প্রতিক্রিয়া স্ট্রিমিং চালু রাখুন এবং অনুরোধে একটি অগ্রগতি
কলব্যাক দিন। stdio-ও বিজ্ঞপ্তি সমর্থন করে।

## অগ্রগতি বিজ্ঞপ্তি ও পরিস্থিতি

এই অংশে MCP-তে অগ্রগতি বিজ্ঞপ্তির ধারণা, সেগুলোর গুরুত্ব এবং Streamable HTTP ব্যবহার করে সেগুলো বাস্তবায়নের পদ্ধতি ব্যাখ্যা করা হয়েছে। আপনার উপলব্ধি আরও দৃঢ় করতে একটি ব্যবহারিক অ্যাসাইনমেন্টও রয়েছে।

অগ্রগতি বিজ্ঞপ্তি হলো দীর্ঘস্থায়ী কাজ চলাকালে সার্ভার থেকে ক্লায়েন্টে পাঠানো রিয়েল-টাইম বার্তা। সম্পূর্ণ প্রক্রিয়া শেষ হওয়ার জন্য অপেক্ষা না করে, সার্ভার ক্লায়েন্টকে বর্তমান অবস্থা সম্পর্কে আপডেট দিতে থাকে। এতে স্বচ্ছতা ও ব্যবহারকারীর অভিজ্ঞতা উন্নত হয় এবং ডিবাগিং সহজ হয়।

**উদাহরণ:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### অগ্রগতি বিজ্ঞপ্তি কীভাবে বাস্তবায়ন করবেন

MCP-তে অগ্রগতি বিজ্ঞপ্তি এভাবে বাস্তবায়ন করতে পারেন:

- **সার্ভারে:** ব্যবহার করুন `ctx.report_progress(progress, total, message)` হিসেবে
  প্রতিটি আইটেম প্রক্রিয়াকরণের সময়, চূড়ান্ত ফলাফল ফেরত দেওয়ার আগে।
- **ক্লায়েন্টে:** আসা মাত্র বিজ্ঞপ্তি গ্রহণ ও দেখানোর জন্য একটি বার্তা হ্যান্ডলার বাস্তবায়ন করুন। এই হ্যান্ডলার বিজ্ঞপ্তি ও চূড়ান্ত ফলাফলের মধ্যে পার্থক্য করে।

এই [অনুশীলনে](#exercise-consume-request-scoped-progress) একটি সম্পূর্ণ
Python ক্লায়েন্ট রয়েছে এবং এর সার্ভারের লিংকও দেওয়া আছে।

## নিরাপত্তা বিবেচনা

যেকোনো সার্ভার বাস্তবায়নে নিরাপত্তাকে সর্বোচ্চ অগ্রাধিকার দিতে হবে, বিশেষ করে MCP-তে Streamable HTTP-এর মতো HTTP-ভিত্তিক ট্রান্সপোর্ট ব্যবহারের সময়।

HTTP-ভিত্তিক ট্রান্সপোর্ট ব্যবহার করে MCP সার্ভার বাস্তবায়নের সময় নিরাপত্তা অত্যন্ত গুরুত্বপূর্ণ হয়ে ওঠে। একাধিক আক্রমণ-সম্ভাবনা ও সুরক্ষা ব্যবস্থা সতর্কতার সঙ্গে বিবেচনা করা প্রয়োজন।

### সংক্ষিপ্ত বিবরণ

HTTP-এর মাধ্যমে MCP সার্ভার প্রকাশ করার সময় নিরাপত্তা অত্যন্ত গুরুত্বপূর্ণ। Streamable HTTP নতুন আক্রমণক্ষেত্র তৈরি করে এবং সতর্ক কনফিগারেশন প্রয়োজন।

নিরাপত্তা বিবেচনার কয়েকটি গুরুত্বপূর্ণ দিক:

- **Host ও Origin যাচাই**: HTTP host এবং যেকোনো `Origin`
  হেডার যাচাই করুন; DNS rebinding থেকে সুরক্ষায় ট্রান্সপোর্টের প্রয়োজন অনুসরণ করুন।
  Origin যাচাই প্রমাণীকরণ নয়; নন-ব্রাউজার ক্লায়েন্ট হেডারটি বাদ দিতে পারে।
- **লুপব্যাকে বাইন্ড করা**: স্থানীয় ডেভেলপমেন্টের জন্য, একটি লুপব্যাক ঠিকানায় বাইন্ড করুন
  যেমন `127.0.0.1` কোনো পাবলিক ইন্টারফেসের বদলে।
- **প্রমাণীকরণ**: প্রমাণীকরণ বাস্তবায়ন করুন (যেমন, API key, OAuth) প্রোডাকশন ডেপ্লয়মেন্টের জন্য।
- **CORS**: ক্রস-অরিজিন রিসোর্স শেয়ারিং কনফিগার করুন (CORS) অ্যাক্সেস সীমিত করার নীতি।
- **HTTPS**: ট্র্যাফিক এনক্রিপ্ট করতে প্রোডাকশনে HTTPS ব্যবহার করুন।

### সেরা অনুশীলন

এ ছাড়াও, MCP স্ট্রিমিং সার্ভারে নিরাপত্তা বাস্তবায়নের সময় অনুসরণ করার মতো কিছু সেরা অনুশীলন এখানে দেওয়া হলো:

- যাচাই না করে কখনোই আগত অনুরোধ বিশ্বাস করবেন না।
- প্রমাণপত্র বা সংবেদনশীল ইনপুট লগ না করে অ্যাক্সেস ও ত্রুটি পর্যবেক্ষণ করুন।
- নিরাপত্তা দুর্বলতা সংশোধনের জন্য নিয়মিত নির্ভরতা আপডেট করুন।

### চ্যালেঞ্জ

MCP স্ট্রিমিং সার্ভারে নিরাপত্তা বাস্তবায়নের সময় কিছু চ্যালেঞ্জের মুখোমুখি হবেন:

- নিরাপত্তা ও ডেভেলপমেন্টের সুবিধার মধ্যে ভারসাম্য রাখা
- বিভিন্ন ক্লায়েন্ট পরিবেশের সঙ্গে সামঞ্জস্য নিশ্চিত করা

## SSE থেকে Streamable HTTP-তে আপগ্রেড করা

পুরোনো HTTP+SSE পরিবহন ব্যবহারকারী অ্যাপ্লিকেশনগুলোর জন্য, Streamable
HTTP-তে স্থানান্তর করুন। Server-Sent Events (SSE) Streamable HTTP-এর মধ্যেও একটি প্রতিক্রিয়া ফরম্যাট হিসেবে থাকে।

### কেন আপগ্রেড করবেন?

দূরবর্তী MCP সার্ভারের জন্য আধুনিক Streamable HTTP ব্যবহার করুন। SSE-তে
POST প্রতিক্রিয়ায় অগ্রগতির তথ্য পাঠানো যায়; তবে এটি অবচিত স্বতন্ত্র
HTTP+SSE পরিবহন বা প্রোটোকল সেশন রেখে দেওয়ার কারণ নয়।

### স্থানান্তরের ধাপ

HTTP+SSE থেকে Streamable HTTP-তে এভাবে স্থানান্তর করুন:

- **সার্ভার আপডেট করুন** চেক-ইন করা সমাধানে দেখানো স্টেটলেস HTTP অ্যাপটি ব্যবহার করতে।
- **ক্লায়েন্ট নির্দিষ্ট করুন** এর `2026-07-28` সংস্করণে এবং প্রকৃত সক্ষমতাগুলো স্পষ্টভাবে শনাক্ত করুন।
- **অগ্রগতির জন্য একটি কলব্যাক যুক্ত করুন** প্রতিটি দীর্ঘমেয়াদি টুল কলের সঙ্গে।
- **ওয়্যার চুক্তি পরীক্ষা করুন**: অনুরোধের মেটাডেটা, রাউটিং হেডার, সম্পূর্ণ ফলাফল,
  অসমর্থিত সংস্করণের ত্রুটি এবং Host/Origin যাচাই।

### সামঞ্জস্য বজায় রাখা

এই নমুনাগুলো নীরবে পুরোনো সংস্করণে নেমে না গিয়ে পুরোনো নেগোশিয়েশন প্রত্যাখ্যান করে।
ক্লায়েন্ট ও সার্ভার একসঙ্গে স্থানান্তর করুন। আলাদা কোনো প্রোডাকশন সামঞ্জস্য
এন্ডপয়েন্টের প্রয়োজন হলে, সেটিকে পৃথক রাখুন এবং এর অবসানের সময়সীমা নথিভুক্ত করুন; এটি
বর্তমান স্পেসিফিকেশনের এই নমুনাগুলোর অংশ নয়।

### চ্যালেঞ্জ

স্থানান্তরের সময় নিচের চ্যালেঞ্জগুলো সমাধান করতে ভুলবেন না:

- সব ক্লায়েন্ট আপডেট করা
- নোটিফিকেশন পৌঁছানোর পদ্ধতির পার্থক্য সামলানো

### অ্যাসাইনমেন্ট: নিজস্ব স্ট্রিমিং MCP অ্যাপ তৈরি করুন

**পরিস্থিতি:**
এমন একটি MCP সার্ভার ও ক্লায়েন্ট তৈরি করুন, যেখানে সার্ভার বিভিন্ন আইটেমের তালিকা প্রক্রিয়া করে (যেমন, ফাইল বা নথি) এবং প্রক্রিয়াকৃত প্রতিটি আইটেমের জন্য একটি নোটিফিকেশন পাঠায়। নোটিফিকেশন আসার সঙ্গে সঙ্গে ক্লায়েন্টের প্রতিটি নোটিফিকেশন দেখানো উচিত।

**ধাপসমূহ:**

1. একটি তালিকা প্রক্রিয়াকরণ এবং প্রতিটি আইটেমের জন্য নোটিফিকেশন পাঠানোর সার্ভার টুল বাস্তবায়ন করুন।
2. আপডেট দেখানোর জন্য প্রতি-কল অগ্রগতি কলব্যাকসহ একটি ক্লায়েন্ট বাস্তবায়ন করুন।
3. সার্ভার ও ক্লায়েন্ট উভয়ই চালিয়ে আপনার বাস্তবায়ন পরীক্ষা করুন এবং নোটিফিকেশনগুলো লক্ষ্য করুন।

[সমাধান](./solution/README.md)

## সারাংশ

Streamable HTTP স্বয়ংসম্পূর্ণ অনুরোধ পাঠায় এবং অনুরোধ চলাকালীন অগ্রগতির
নোটিফিকেশন ফেরত দিতে পারে। স্থানীয় লুপব্যাক উদাহরণগুলো দূরবর্তীভাবে স্থাপন করার
আগে অতিরিক্ত নিরাপত্তা নিয়ন্ত্রণ প্রয়োজন।

## আপনার বোধ যাচাই করুন

অনুরোধ-নির্দিষ্ট অগ্রগতি নোটিফিকেশন কোথায় আসে? প্রতিক্রিয়া স্ট্রিমে,
যে অনুরোধ থেকে সেগুলো তৈরি হয়েছে তার চূড়ান্ত প্রতিক্রিয়ার আগে।

## আরও পড়ুন ও এরপর কী?

MCP স্ট্রিমিং নিয়ে আপনার যাত্রা চালিয়ে যেতে এবং জ্ঞান বাড়াতে, এই বিভাগে আরও সম্পদ ও উন্নত অ্যাপ্লিকেশন তৈরির জন্য প্রস্তাবিত পরবর্তী পদক্ষেপ দেওয়া হয়েছে।

### আরও পড়ুন

- [Microsoft: .NET-এ HTTP প্রতিক্রিয়া স্ট্রিম পড়ুন](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core-এ CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: স্ট্রিমিং অনুরোধ](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### এরপর কী?

- রিয়েল-টাইম অ্যানালিটিক্স, চ্যাট বা যৌথ সম্পাদনার জন্য স্ট্রিমিং ব্যবহার করে এমন আরও উন্নত MCP টুল তৈরি করে দেখুন।
- ফ্রন্টএন্ড ফ্রেমওয়ার্কের সঙ্গে MCP স্ট্রিমিং একীভূত করার বিষয়ে জানুন (React, Vue ইত্যাদি) লাইভ UI আপডেটের জন্য।
- পরবর্তী: [MCP Inspector দিয়ে ডিবাগ করা](../13-mcp-inspector/README.md).
- ঐচ্ছিক: [Microsoft Foundry Toolkit ব্যবহার করুন](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->