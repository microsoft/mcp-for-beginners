# মৌলিক ক্যালকুলেটর MCP পরিষেবা

> [!NOTE]
> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> এতে Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 এবং Java 25 LTS ব্যবহার করা হয়েছে।
> এই `MODERN` ট্রান্সপোর্টে স্বতন্ত্র POST অনুরোধ পরিবেশিত হয় `/mcp`.

এই পরিষেবাটি Model Context Protocol-এর মাধ্যমে মৌলিক ক্যালকুলেটর কার্যক্রম সরবরাহ করে (MCP) WebFlux Streamable HTTP ট্রান্সপোর্টসহ Spring Boot ব্যবহার করে। MCP বাস্তবায়ন সম্পর্কে শেখা নতুনদের জন্য এটি একটি সাধারণ উদাহরণ হিসেবে তৈরি করা হয়েছে।

## আপনি যা শিখবেন

একটি স্থানীয় HTTP সার্ভার তৈরি করুন এবং এর ক্যালকুলেটর টুলগুলো খুঁজে বের করুন বা কল করুন।

আরও তথ্যের জন্য দেখুন [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) রেফারেন্স ডকুমেন্টেশন।


## পরিষেবাটি ব্যবহার করুন

MCP প্রোটোকলের মাধ্যমে পরিষেবাটি নিচের টুলগুলো প্রকাশ করে:

- `add(a, b)`: দুটি সংখ্যা যোগ করুন
- `subtract(a, b)`: দ্বিতীয় সংখ্যাটি প্রথমটি থেকে বিয়োগ করুন
- `multiply(a, b)`: দুটি সংখ্যা গুণ করুন
- `divide(a, b)`: প্রথম সংখ্যাটিকে দ্বিতীয় সংখ্যা দিয়ে ভাগ করুন (শূন্য পরীক্ষা-সহ)
- `power(base, exponent)`: একটি সংখ্যার ঘাত নির্ণয় করুন
- `squareRoot(number)`: বর্গমূল নির্ণয় করুন (ঋণাত্মক সংখ্যা পরীক্ষা-সহ)
- `modulus(a, b)`: ভাগ করার পর অবশিষ্ট নির্ণয় করুন
- `absolute(number)`: পরম মান নির্ণয় করুন
- `help()`: উপলভ্য ক্যালকুলেটর অপারেশনগুলোর তালিকা দেখান

## পূর্বশর্ত

- Java 25 LTS (JDK), উদাহরণস্বরূপ [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)। অন্তর্ভুক্ত Maven wrapper Maven 3.9.16 ডাউনলোড করে।
- [Node.js 26.14.0 LTS](https://nodejs.org/) সার্ভার পরীক্ষা করার জন্য `npx`,
  MCP Inspector দিয়ে।

এই ডিরেক্টরি থেকে নিচের কমান্ডগুলো চালান।

## নির্ভরতা

প্রকল্পটির জন্য নিচের গুরুত্বপূর্ণ নির্ভরতাগুলো প্রয়োজন:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

ট্রান্সপোর্ট নির্বাচন করা হয় `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

সার্ভারটি এখানে সংযোগ স্থাপন করে `127.0.0.1`। এর SDK হেডার যাচাইকারী কেবল লুপব্যাক
Host এবং Origin মান অনুমোদন করে। এর জন্য সেশন বা initialization
হ্যান্ডশেকের প্রয়োজন হয় না: প্রতিটি অনুরোধে এর সংস্করণ ও সক্ষমতা থাকে।
এই স্থানীয় উদাহরণে কলকারীদের প্রমাণীকরণ করা হয় না; এটি সর্বসাধারণের জন্য উন্মুক্ত করবেন না।

## প্রকল্পটি বিল্ড করুন

Maven wrapper ব্যবহার করে প্রকল্পটি বিল্ড করুন:

```bash
./mvnw clean verify
```

Windows-এ ব্যবহার করুন `.\mvnw.cmd clean verify`। পরীক্ষাগুলো একটি এলোমেলো স্থানীয় পোর্ট চালু করে,
নয়টি টুলই খুঁজে বের করতে ও কল করতে অফিসিয়াল SDK ক্লায়েন্ট ব্যবহার করে এবং
ওয়্যার-স্তরের ফলাফলের ধরন, ক্যাশ নীতি, সংস্করণের অমিল ও Origin প্রত্যাখ্যান পরীক্ষা করে।

## সার্ভার চালান

### Java ব্যবহার করুন

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

সার্ভারটি এখানে শুনছে `127.0.0.1:8080`। পরীক্ষা করার সময় এটি চালু রাখুন,
কারণ Inspector HTTP-এর মাধ্যমে এর সঙ্গে সংযোগ করে। এটি যাচাই করুন
`curl http://127.0.0.1:8080/health`; প্রতিক্রিয়ায় রয়েছে `"status":"UP"`.

### MCP Inspector ব্যবহার করুন

MCP পরিষেবাগুলোর সঙ্গে কাজ করার জন্য MCP Inspector একটি সহায়ক টুল। এই ক্যালকুলেটর পরিষেবার সঙ্গে এটি ব্যবহার করতে:

1. **MCP Inspector ইনস্টল করে চালান** নতুন একটি টার্মিনাল উইন্ডোতে:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ওয়েব UI খুলুন** অ্যাপটিতে প্রদর্শিত URL-এ ক্লিক করে (সাধারণত http://localhost:6274)

3. **সংযোগ কনফিগার করুন**:
   - ট্রান্সপোর্টের ধরন "Streamable HTTP" নির্ধারণ করুন
   - চালু থাকা সার্ভারের MCP এন্ডপয়েন্টের URL নির্ধারণ করুন:
     `http://127.0.0.1:8080/mcp`
   - "Connect"-এ ক্লিক করুন

4. **টুলগুলো ব্যবহার করুন**:
   - উপলভ্য ক্যালকুলেটর অপারেশন দেখতে "List Tools"-এ ক্লিক করুন
   - একটি টুল বেছে নিয়ে অপারেশন চালাতে "Run Tool"-এ ক্লিক করুন

এই ঐতিহাসিক Inspector 0.10.2 ছবিতে একটি টুল কল দেখানো হয়েছে। এতে রয়েছে
অপ্রচলিত HTTP+SSE ট্রান্সপোর্ট, উপরের বর্তমান সংযোগ সেটিংস নয়।

![আগের Inspector-এ ভাগের ইনপুট ও 0.50-এর সফল ফলাফল দেখানো হয়েছে।](../../../../../../translated_images/bn/tool.40e180a7b0d0fe20.webp)

### CLI মোডে MCP Inspector ব্যবহার করুন

সার্ভার চালু থাকলে কমান্ড লাইন থেকেও পরীক্ষা করতে পারেন:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

এর `add` ফলাফলের লেখা হলো `5.00 + 3.00 = 8.00`। এর অন্যান্য ক্ষেত্র
Inspector-এর আউটপুটে ভিন্ন হতে পারে।

স্পষ্টভাবে পাস করুন `--protocol-era modern` : তাৎক্ষণিক Inspector লক্ষ্যগুলো অন্যথায়
পুরোনো প্রোটোকল-যুগে ডিফল্ট হয়। Inspector তার CLI আউটপুট স্বাভাবিকীকরণ করে;
সার্ভারের কাঁচা প্রতিক্রিয়াতেও থাকে `resultType: "complete"`, যা
স্বয়ংক্রিয় ওয়্যার পরীক্ষায় যাচাই করা হয়।

## সমস্যা সমাধান

ক্লায়েন্ট সংযোগ করতে না পারলে, সার্ভারটি 8080 পোর্টে চলছে কি না পরীক্ষা করুন।
আপনার npm রেজিস্ট্রিতে নির্দিষ্ট Inspector প্যাকেজটি না থাকলে, ব্যবহার করুন
[সোর্স থেকে বিল্ড করার নির্দেশনা](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
শুধু CLI ব্যবহারের বিকল্প হিসেবে।

## আপনার বোঝাপড়া যাচাই করুন

Inspector ব্যবহার করার সময় Java সার্ভার চালু রাখা কেন জরুরি? Inspector সংযোগ করে
সার্ভার চালু করার বদলে সার্ভারের বিদ্যমান HTTP এন্ডপয়েন্টে।

## সারসংক্ষেপ

স্থানীয় সার্ভারটি Streamable HTTP-এর মাধ্যমে ক্যালকুলেটর টুল প্রকাশ করে।

## এরপর কী

এগিয়ে যান [আপনার প্রথম ক্লায়েন্টে](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->