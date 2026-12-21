# মৌলিক ক্যালকুলেটর MCP পরিষেবা

> [!NOTE]
> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS ব্যবহার করুন (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 এবং LangChain4j 1.24.1।
> এই `MODERN` ট্রান্সপোর্টে স্বতন্ত্র POST অনুরোধ পরিবেশন করা হয় `/mcp`.

এই পরিষেবাটি Model Context Protocol-এর মাধ্যমে ক্যালকুলেটরের মৌলিক কার্যক্রম সরবরাহ করে (MCP) WebFlux Streamable HTTP ট্রান্সপোর্টসহ Spring Boot ব্যবহার করে। MCP বাস্তবায়ন সম্পর্কে শেখা নতুনদের জন্য এটি একটি সহজ উদাহরণ হিসেবে তৈরি করা হয়েছে।

আরও তথ্যের জন্য দেখুন [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) রেফারেন্স ডকুমেন্টেশন।

## আপনি যা শিখবেন

একটি স্থানীয় ক্যালকুলেটর সার্ভার তৈরি করুন, এর টুলগুলো খুঁজে বের করুন এবং পার্থক্য বুঝুন
একটি অফলাইন প্রোটোকল পরীক্ষা ও মডেল-চালিত ক্লায়েন্টের মধ্যে।

## পূর্বশর্ত

দেখে নিন [প্রথম-সার্ভার পাঠটি](../../../01-first-server/README.md) এবং
Java 25 ইনস্টল করুন। প্রয়োজন হলে অন্তর্ভুক্ত Maven wrapper Maven ডাউনলোড করে।
Inspector-এর জন্য Node.js 26.14.0 দরকার; ঐচ্ছিক মডেল ক্লায়েন্টের জন্য আরও দরকার
Microsoft Foundry deployment এবং পরিচয়পত্র।

## সংক্ষিপ্ত বিবরণ

পরিষেবাটিতে রয়েছে:
- Streamable HTTP ট্রান্সপোর্টের সমর্থন (`/mcp` এন্ডপয়েন্ট)
- Spring AI-এর মাধ্যমে স্বয়ংক্রিয় টুল নিবন্ধন `@Tool` অ্যানোটেশন
- ক্যালকুলেটরের মৌলিক ফাংশন:
  - যোগ, বিয়োগ, গুণ, ভাগ
  - ঘাত নির্ণয় এবং বর্গমূল
  - মডুলাস (ভাগশেষ) এবং পরম মান
  - অপারেশনের বিবরণ জানার সহায়তা ফাংশন

## পরিষেবাটি ব্যবহার করুন

MCP প্রোটোকলের মাধ্যমে পরিষেবাটি নিম্নলিখিত API এন্ডপয়েন্টগুলো প্রকাশ করে:

- `add(a, b)`: দুটি সংখ্যা যোগ করুন
- `subtract(a, b)`: প্রথম সংখ্যা থেকে দ্বিতীয় সংখ্যাটি বিয়োগ করুন
- `multiply(a, b)`: দুটি সংখ্যা গুণ করুন
- `divide(a, b)`: প্রথম সংখ্যাটিকে দ্বিতীয় সংখ্যা দিয়ে ভাগ করুন (শূন্য যাচাইসহ)
- `power(base, exponent)`: একটি সংখ্যার ঘাত নির্ণয় করুন
- `squareRoot(number)`: বর্গমূল নির্ণয় করুন (ঋণাত্মক সংখ্যা যাচাইসহ)
- `modulus(a, b)`: ভাগ করার সময় ভাগশেষ নির্ণয় করুন
- `absolute(number)`: পরম মান নির্ণয় করুন
- `help()`: উপলভ্য অপারেশন সম্পর্কে তথ্য নিন

## ক্লায়েন্ট পরীক্ষা করুন

একটি সাধারণ পরীক্ষামূলক ক্লায়েন্ট অন্তর্ভুক্ত আছে `com.microsoft.mcp.sample.client` প্যাকেজে। `SDKClient` ক্লাসটি ক্যালকুলেটর পরিষেবার উপলভ্য অপারেশনগুলো প্রদর্শন করে।

## LangChain4j ক্লায়েন্ট ব্যবহার করুন

প্রকল্পে একটি LangChain4j উদাহরণ ক্লায়েন্ট রয়েছে
`com.microsoft.mcp.sample.client.LangChain4jClient` যা প্রদর্শন করে কীভাবে
ক্যালকুলেটর পরিষেবাটিকে Microsoft Foundry মডেলের সঙ্গে একীভূত করতে হয়।

### পূর্বশর্ত

1. একটি Microsoft Foundry রিসোর্স তৈরি করুন এবং একটি সক্রিয় মডেল স্থাপন করুন, যেমন
   `gpt-5.1`.
2. মডেল এন্ডপয়েন্ট, API কী এবং deployment-এর নাম সেট করুন:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell-এ ব্যবহার করুন:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. দেখে নিন
   [Microsoft Foundry মডেল অবসরের সময়সূচি](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   deployment বেছে নেওয়ার আগে।
4. নিশ্চিত করুন যে ক্যালকুলেটর সার্ভারটি চালু আছে `localhost:8080`.

### LangChain4j ক্লায়েন্ট চালান

এই উদাহরণে দেখানো হয়েছে:
- Streamable HTTP ট্রান্সপোর্টের মাধ্যমে ক্যালকুলেটর MCP সার্ভারের সঙ্গে সংযোগ স্থাপন (`http://localhost:8080/mcp`)
- ক্যালকুলেটরের কার্যক্রম ব্যবহার করে চ্যাটবট তৈরি করতে LangChain4j ব্যবহার
- স্থাপিত Microsoft Foundry মডেলের সঙ্গে একীভূতকরণ

কার্যকারিতা প্রদর্শনের জন্য ক্লায়েন্টটি নিচের নমুনা প্রশ্নগুলো পাঠায়:
1. দুটি সংখ্যার যোগফল গণনা করা
2. একটি সংখ্যার বর্গমূল নির্ণয় করা
3. উপলভ্য ক্যালকুলেটর অপারেশন সম্পর্কে সহায়তার তথ্য পাওয়া

সার্ভার চালু থাকা অবস্থায়, এই প্রকল্প ডিরেক্টরিতে দ্বিতীয় একটি টার্মিনাল খুলে
ক্লায়েন্টটি চালান। ক্লায়েন্টটি test sources-এ রয়েছে, তাই এর test
classpath দরকার:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell-এ ব্যবহার করুন:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

মডেলটি কীভাবে ক্যালকুলেটর টুল ব্যবহার করছে তা দেখতে কনসোলের আউটপুট দেখুন।
স্থাপিত মডেলের ওপর নির্ভর করে প্রতিক্রিয়া ভিন্ন হতে পারে। ক্লায়েন্ট অনুরোধ ও
প্রতিক্রিয়া লগ করে, তাই সংবেদনশীল তথ্যযুক্ত লগ শেয়ার করবেন না।

### Microsoft Foundry মডেল কনফিগারেশন

LangChain4j ক্লায়েন্টটি Microsoft Foundry থেকে প্রকাশিত Azure OpenAI v1-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট ব্যবহার করে:
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` মডেলকে যে নাম দেওয়া হয়েছিল তার সঙ্গে অবশ্যই মিলতে হবে
স্থাপনের সময়; এটি অন্তর্নিহিত মডেলের নাম থেকে আলাদা হতে পারে।

## নির্ভরতা

প্রকল্পটির জন্য নিম্নলিখিত প্রধান নির্ভরতাগুলো প্রয়োজন:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

সার্ভারটি Streamable HTTP ট্রান্সপোর্টে স্যুইচ করে `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## প্রকল্পটি বিল্ড করুন

Maven ব্যবহার করে প্রকল্পটি বিল্ড করুন:
```bash
./mvnw clean verify
```

Windows-এ চালান `.\mvnw.cmd clean verify`. পরীক্ষাগুলো একটি এলোমেলো loopback
পোর্ট চালু করে এবং প্রতিটি ক্যালকুলেটর টুল খুঁজে বের করতে ও কল করতে MCP Java SDK 2.2.0 এবং LangChain4j 1.24.1 ব্যবহার করে।
প্রতিটি ক্যালকুলেটর টুল।
ক্লাউড পরিচয়পত্রের প্রয়োজন নেই। Microsoft Foundry-তে সরাসরি কল করা
একটি পৃথক ধাপ, যার জন্য পরিচয়পত্র দরকার।

সার্ভারটি bind করে `127.0.0.1` এবং Host ও Origin হেডারগুলো loopback allowlist-এর সঙ্গে যাচাই করে। প্রতিটি অনুরোধে নিজস্ব সংস্করণ ও সক্ষমতা থাকে।
প্রতিটি অনুরোধে নিজস্ব সংস্করণ ও সক্ষমতা থাকে।

## সার্ভার চালান

### Java ব্যবহার করুন

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector ব্যবহার করুন

MCP পরিষেবার সঙ্গে যোগাযোগের জন্য MCP Inspector একটি সহায়ক টুল। এই ক্যালকুলেটর পরিষেবার সঙ্গে এটি ব্যবহার করতে:

1. **MCP Inspector ইনস্টল করে চালান** নতুন একটি টার্মিনাল উইন্ডোতে:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ওয়েব UI-তে প্রবেশ করুন** অ্যাপটি যে URL দেখায় তাতে ক্লিক করে (সাধারণত http://localhost:6274)

3. **সংযোগ কনফিগার করুন**:
   - ট্রান্সপোর্টের ধরন "Streamable HTTP" নির্ধারণ করুন
   - চালু থাকা সার্ভারের MCP এন্ডপয়েন্টের URL নির্ধারণ করুন: `http://127.0.0.1:8080/mcp`
   - "Connect"-এ ক্লিক করুন

4. **টুলগুলো ব্যবহার করুন**:
   - উপলভ্য ক্যালকুলেটর অপারেশন দেখতে "List Tools"-এ ক্লিক করুন
   - একটি টুল বেছে নিয়ে অপারেশন চালাতে "Run Tool"-এ ক্লিক করুন

Inspector v0.10.2-এর নিচের পুরোনো স্ক্রিনশটটি কেবল একটি `divide`
ফলাফল দেখায়। এর SSE ট্রান্সপোর্ট এবং `/sse` URL উপরের বর্তমান সেটআপের সঙ্গে মেলে না।

![পুরোনো Inspector-এ 1-কে 2 দিয়ে ভাগ করে সফলভাবে 0.50 পাওয়া দেখানো হয়েছে।](../../../../../../translated_images/bn/tool.c75a0b2380efcf1a.webp)

বর্তমান প্রোটোকল CLI দিয়ে নির্ধারিতভাবে যাচাই করতে, প্রোটোকল যুগটি স্পষ্টভাবে উল্লেখ করুন:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

টুলটি ফেরত দেয় `5.00 + 3.00 = 8.00`. অন্যথায় Inspector-এ সরাসরি দেওয়া টার্গেটগুলো
ডিফল্টভাবে পুরোনো প্রোটোকল যুগ ব্যবহার করে।

### Docker ব্যবহার করুন

কনটেইনারে স্থাপনের জন্য প্রকল্পটিতে একটি Dockerfile রয়েছে:

1. **Docker image তৈরি করুন**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker container চালান**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

এতে যা হবে:
- Maven 3.9.16 এবং Eclipse Temurin 25 ব্যবহার করে বহু-ধাপের Docker image তৈরি হবে
- অপ্টিমাইজ করা কনটেইনার image তৈরি হবে
- 8080 পোর্টে পরিষেবাটি প্রকাশ করা হবে
- কনটেইনারের ভেতরে MCP ক্যালকুলেটর পরিষেবা চালু হবে

আপনি পরিষেবাটিতে প্রবেশ করতে পারবেন `http://localhost:8080` কনটেইনার চালু হলে।
`SERVER_ADDRESS` কনটেইনার পোর্ট ফরওয়ার্ডিংয়ের অনুমতি দেয়; প্রকাশিত হোস্ট পোর্টটি
শুধু loopback-এ সীমাবদ্ধ থাকে। স্থানীয় নয় এমন deployment-এর আগে allowlist ও অনুমোদন যাচাই করুন।
কনটেইনারে চালানো Maven পরীক্ষাগুলো থেকে আলাদা।

## সমস্যা সমাধান

### মডেল সংযোগের সাধারণ সমস্যা

1. **প্রমাণীকরণ ত্রুটি**: নিশ্চিত করুন যে `AZURE_OPENAI_API_KEY` এর অন্তর্ভুক্ত
   রিসোর্সটি `AZURE_OPENAI_ENDPOINT`.
2. **Deployment খুঁজে পাওয়া যায়নি**: নিশ্চিত করুন যে `AZURE_OPENAI_DEPLOYMENT` হুবহু মেলে
   Microsoft Foundry-তে থাকা deployment-এর নামের সঙ্গে।
3. **হারের সীমা অতিক্রম**: deployment-এর কোটা যাচাই করুন এবং পরিষেবা থেকে
   ফেরত পাওয়া বিরতির পর আবার চেষ্টা করুন।
4. **ক্যালকুলেটর সংযোগ প্রত্যাখ্যাত হয়েছে**: নিশ্চিত করুন যে সার্ভারটি এই পোর্টে চলছে
   8080. LangChain4j ক্লায়েন্ট ব্যবহার করে `localhost`; অন্যদিকে সার্ভারটি শুনছে
   IPv4 loopback-এ (`127.0.0.1`). যদি `localhost` আপনার মেশিনে IPv6-এ resolve হয়, Maven ক্লায়েন্ট চালানোর আগে Java-কে IPv4 অগ্রাধিকার দিতে কনফিগার করুন:
   আপনার মেশিনে IPv6-এ resolve হয়, Maven ক্লায়েন্ট চালানোর আগে Java-কে IPv4 অগ্রাধিকার দিতে কনফিগার করুন:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX shell-এ ব্যবহার করুন
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` এর পরিবর্তে।

আরও সহায়তার জন্য দেখুন
[LangChain4j ডকুমেন্টেশন](https://github.com/langchain4j/langchain4j) এবং
[Microsoft Foundry ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-foundry/).

## আপনার উপলব্ধি যাচাই করুন

স্থানীয় পরীক্ষা পাস করতে কি সরাসরি মডেল deployment দরকার? না। Maven পরীক্ষাগুলো
স্থানীয় fixture ব্যবহার করে; সরাসরি মডেল কলের জন্য আলাদা পরিচয়পত্র ও deployment দরকার।

## সারসংক্ষেপ

ক্যালকুলেটরটি স্থানীয় Streamable HTTP-এর মাধ্যমে গাণিতিক টুল প্রকাশ করে। অফলাইন
পরীক্ষাগুলো ঐচ্ছিক মডেল ক্লায়েন্ট থেকে আলাদাভাবে MCP পরিষেবা যাচাই করে।

## এরপর কী

এগিয়ে যান [আপনার প্রথম ক্লায়েন্ট তৈরি করতে](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->