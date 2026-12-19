# MCP দিয়ে শুরু করা

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** শুরুর পর্যায়। **পরিকল্পিত সময়:** সেটআপের সময় বাদে ৪৫–৯০ মিনিট।
**পূর্বশর্ত:** [মূল ধারণা](../../01-CoreConcepts/README.md) এবং প্রাথমিক
আপনার পছন্দের ভাষায় প্রোগ্রামিং।

**পাঠক্রম:** [আগের পাঠ: মূল ধারণা](../../01-CoreConcepts/README.md) |
[পরের পাঠ: একটি ক্লায়েন্ট তৈরি করুন](../02-client/README.md).

Model Context Protocol-এর সঙ্গে আপনার প্রথম পদক্ষেপে স্বাগতম (MCP)! আপনি MCP-তে নতুন হোন বা নিজের জ্ঞান আরও গভীর করতে চান—এই নির্দেশিকা আপনাকে প্রয়োজনীয় সেটআপ ও উন্নয়ন প্রক্রিয়ার মধ্য দিয়ে নিয়ে যাবে। MCP কীভাবে AI মডেল ও অ্যাপ্লিকেশনের মধ্যে নির্বিঘ্ন সংযোগ ঘটায়, তা আপনি জানবেন; পাশাপাশি MCP-চালিত সমাধান তৈরি ও পরীক্ষা করার জন্য কীভাবে দ্রুত পরিবেশ প্রস্তুত করতে হয়, সেটিও শিখবেন।

> সংক্ষেপে; আপনি AI অ্যাপ তৈরি করলে জানেন যে, আপনার LLM-এ টুল ও অন্যান্য রিসোর্স যোগ করা যায় (বৃহৎ ভাষা মডেল)LLM-কে আরও জ্ঞানসমৃদ্ধ করতে। তবে, ওই টুল ও রিসোর্সগুলো কোনো সার্ভারে রাখলে, অ্যাপ ও সার্ভারের সক্ষমতাগুলো যে কোনো ক্লায়েন্ট ব্যবহার করতে পারে/LLM ছাড়াই।

## সংক্ষিপ্ত বিবরণ

এই পাঠে একটি প্রাথমিক MCP সার্ভার তৈরি ও পরীক্ষা করার নির্দেশনা দেওয়া হয়েছে।
পরের পাঠে এর সঙ্গে সংযোগ স্থাপনকারী একটি ক্লায়েন্ট পরিচয় করানো হবে।

Model Context Protocol (MCP) একটি উন্মুক্ত প্রোটোকল, যা অ্যাপ্লিকেশনগুলো LLM-কে কীভাবে প্রসঙ্গ সরবরাহ করবে তা মানসম্মত করে। MCP-কে AI অ্যাপ্লিকেশনের জন্য USB-C পোর্টের মতো ভাবুন—এটি AI মডেলকে বিভিন্ন ডেটা উৎস ও টুলের সঙ্গে সংযুক্ত করার একটি মানসম্মত উপায় দেয়।

## শেখার লক্ষ্য

এই পাঠের শেষে আপনি পারবেন:

- C-তে MCP-এর জন্য উন্নয়ন পরিবেশ সেট আপ করতে#, Java, Python, TypeScript ও Rust-এ
- ভাষাভিত্তিক টুল ও রিসোর্সসহ একটি স্থানীয় MCP সার্ভার তৈরি করতে
- সার্ভার পরীক্ষা করতে এবং সাধারণ সেটআপ-সংক্রান্ত সমস্যা সমাধান করতে

## আপনার MCP পরিবেশ সেট আপ করা

MCP নিয়ে কাজ শুরু করার আগে, আপনার উন্নয়ন পরিবেশ প্রস্তুত করা এবং প্রাথমিক কর্মপ্রবাহ বোঝা গুরুত্বপূর্ণ। MCP দিয়ে নির্বিঘ্নে কাজ শুরু করতে এই অংশে প্রাথমিক সেটআপের ধাপগুলো দেখানো হবে।

### পূর্বশর্ত

MCP উন্নয়নে ঝাঁপিয়ে পড়ার আগে নিশ্চিত করুন যে আপনার কাছে রয়েছে:

- **উন্নয়ন পরিবেশ**: আপনার নির্বাচিত ভাষার জন্য (C#, Java, Python, TypeScript অথবা Rust)
- **IDE/এডিটর**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm অথবা যেকোনো আধুনিক কোড এডিটর
- **প্যাকেজ ম্যানেজার**: NuGet, Maven/Gradle, pip, npm/yarn অথবা Cargo
- **API কী**: স্থানীয় সার্ভারের জন্য প্রয়োজন নেই। AI
  সার্ভার কল করে এমন উদাহরণে কী লাগতে পারে; কখনোই সেটি সোর্স কন্ট্রোলে কমিট করবেন না।

## প্রাথমিক MCP সার্ভারের কাঠামো

একটি MCP সার্ভারে সাধারণত থাকে:

- **সার্ভার কনফিগারেশন**: পোর্ট, প্রমাণীকরণ এবং অন্যান্য সেটিংসের ব্যবস্থা
- **রিসোর্স**: LLM-গুলোর জন্য উপলভ্য ডেটা ও প্রসঙ্গ
- **টুল**: মডেল যেসব কার্যকারিতা আহ্বান করতে পারে
- **প্রম্পট**: টেক্সট তৈরি বা বিন্যস্ত করার টেমপ্লেট

অনুশীলনে, আপনি একটি সার্ভার তৈরি করবেন, একটি টুল নিবন্ধন করবেন এবং সেটি চালু করবেন, যাতে এটি
অনুরোধ সামলাতে পারে। TypeScript উদাহরণে একটি অভিবাদন রিসোর্সও নিবন্ধিত হয়
এবং একটি কোড-পর্যালোচনা প্রম্পট।

### একটি অনুরোধ ও প্রতিক্রিয়া দেখতে যেমন

SDK আপনার জন্য JSON-RPC এনভেলপ তৈরি করে, তবে লগ বা Inspector ট্রেস পড়ার সময়
এটি চিনতে পারা কাজে লাগে। এখানে রয়েছে একটি `tools/call` আপনার তৈরি করা টুলের
`add` অনুরোধ, এরপর তার ফলাফল। এর কাঠামো মিলে যায়
কোর্সের [ভাগ করা ওয়্যার ট্রান্সক্রিপ্টের সঙ্গে](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| ক্ষেত্র | এর অর্থ |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 ফ্রেমিং। ক্লায়েন্ট অনুরোধের `id` পুনরাবৃত্তি করে, যাতে ক্লায়েন্ট সেগুলো মেলাতে পারে। পুনরায় চেষ্টা করলে নতুন `id`. |
| `method`, `params.name`, `params.arguments` | করণীয়: এই আর্গুমেন্টগুলো দিয়ে `add` টুলটি কল করুন। |
| `_meta` › `protocolVersion` | প্রতিটি অনুরোধে আবশ্যক। সংস্করণটি সমর্থন না করলে সার্ভার `-32022` উত্তর দেয়। |
| `_meta` › `clientCapabilities` | প্রতিটি অনুরোধে আবশ্যক, এমনকি এটি ফাঁকা হলেও। সার্ভারগুলোকে আগের অনুরোধ থেকে সক্ষমতা অনুমান করা চলবে না। |
| `_meta` › `clientInfo` | ঐচ্ছিক। ক্লায়েন্টদের এটি পাঠানো উচিত। এটি ব্যবহারকারীর নিজের দেওয়া ও যাচাইবিহীন তথ্য, তাই নিরাপত্তা-সংক্রান্ত সিদ্ধান্তে সার্ভারের এটি ব্যবহার করা উচিত নয়। পরিচয়-প্রমাণ HTTP-এর মতো ট্রান্সপোর্টে পাঠাতে হবে, `Authorization` এখানে নয়। |
| `result.resultType` | 2026-07-28-এর ফলাফলে আবশ্যক। `complete` মানে এটিই চূড়ান্ত উত্তর। |
| `result.content` | টুলের আউটপুট। টুল কল ব্যর্থ হলেও ফলাফল পাওয়া যায়, যার মধ্যে থাকে `isError: true`. |
| `result._meta` › `serverInfo` | ঐচ্ছিক। সার্ভারের এটি পাঠানো উচিত; এটি ব্যবহারকারীর নিজের দেওয়া তথ্য, যেমন `clientInfo`. |

এর আগে কোনো `initialize` হ্যান্ডশেক নেই এবং কোনো সেশন ID-ও নেই: প্রতিটি
অনুরোধে নিজস্ব সংস্করণ ও সক্ষমতা থাকে। HTTP-এর ক্ষেত্রে একই মানগুলো
এছাড়াও প্রতিফলিত হয় `Mcp-Method`, `Mcp-Name`এবং `MCP-Protocol-Version`
হেডারগুলোতে, যেগুলোর সঙ্গে পরিচিত হবেন [HTTP স্ট্রিমিং](../06-http-streaming/README.md).
প্রতি অনুরোধের সব ক্ষেত্রের তালিকার জন্য দেখুন
[সাধারণ ক্ষেত্রসমূহ: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## পরীক্ষা ও ডিবাগিং

আপনার MCP সার্ভার পরীক্ষা শুরু করার আগে, ডিবাগিংয়ের জন্য উপলভ্য টুল ও সর্বোত্তম পদ্ধতিগুলো বোঝা গুরুত্বপূর্ণ। কার্যকর পরীক্ষা নিশ্চিত করে যে সার্ভার প্রত্যাশামতো কাজ করছে এবং সমস্যা দ্রুত শনাক্ত ও সমাধান করতে সাহায্য করে। MCP বাস্তবায়ন যাচাই করার প্রস্তাবিত পদ্ধতিগুলো নিচের অংশে তুলে ধরা হয়েছে।

MCP-তে সার্ভার পরীক্ষা ও ডিবাগ করতে সাহায্যকারী টুল রয়েছে:

- **Inspector টুল**, এই গ্রাফিক্যাল ইন্টারফেসের মাধ্যমে আপনি সার্ভারের সঙ্গে সংযোগ করে টুল, প্রম্পট ও রিসোর্স পরীক্ষা করতে পারবেন।
- **curl**, এছাড়াও curl-এর মতো কমান্ড-লাইন টুল বা HTTP কমান্ড তৈরি ও চালাতে পারে এমন অন্য ক্লায়েন্ট দিয়ে সার্ভারের সঙ্গে সংযোগ করতে পারবেন।

### MCP Inspector ব্যবহার

এই [MCP Inspector](https://github.com/modelcontextprotocol/inspector) একটি দৃশ্যমান পরীক্ষা-টুল, যা আপনাকে সাহায্য করে:

1. **সার্ভারের সক্ষমতা খুঁজে বের করতে**: উপলভ্য রিসোর্স, টুল ও প্রম্পট স্বয়ংক্রিয়ভাবে শনাক্ত করতে
2. **টুল চালানো পরীক্ষা করতে**: বিভিন্ন প্যারামিটার দিয়ে চেষ্টা করে তাৎক্ষণিকভাবে প্রতিক্রিয়া দেখতে
3. **সার্ভারের মেটাডেটা দেখতে**: সার্ভারের তথ্য, স্কিমা ও কনফিগারেশন পরীক্ষা করতে

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

তৈরি করা [TypeScript সমাধানটি](./solution/typescript/README.md).
Inspector-এ আধুনিক প্রোটোকল যুগ নির্বাচন করুন, তারপর সার্ভারের সঙ্গে সংযোগ করে
এর টুলগুলো তালিকাভুক্ত করুন। আপনার npm রেজিস্ট্রিতে 2.18.0 সংস্করণটি না থাকলে দেখুন
এই [Inspector পাঠটি](../13-mcp-inspector/README.md#installation) সেই
আনুষ্ঠানিক রিলিজের বিকল্পটির জন্য।

পুরোনো এই Inspector 0.8.0 স্ক্রিনশটে সংযুক্ত stdio সার্ভারটি দেখা যাচ্ছে:
সবুজ **সংযুক্ত** নির্দেশকটি দৃশ্যমান। এর বিন্যাস ও ট্যাবগুলো
Inspector 2.18.0-এর রেফারেন্স নয়।

![সংযুক্ত stdio সার্ভার ও সবুজ Connected নির্দেশকসহ Inspector 0.8.0।](../../../../translated_images/bn/connected.73d1e042c24075d3.webp)

## সাধারণ সেটআপ-সমস্যা ও সমাধান

| সমস্যা | সম্ভাব্য সমাধান |
|-------|-------------------|
| সংযোগ প্রত্যাখ্যাত | সার্ভার চলছে কি না এবং পোর্টটি সঠিক কি না যাচাই করুন |
| টুল চালানোর ত্রুটি | প্যারামিটার যাচাই ও ত্রুটি সামলানোর ব্যবস্থা পর্যালোচনা করুন |
| প্রমাণীকরণ ব্যর্থতা | API কী ও অনুমতি যাচাই করুন |
| স্কিমা যাচাইকরণে ত্রুটি | প্যারামিটারগুলো নির্ধারিত স্কিমার সঙ্গে মেলে কি না নিশ্চিত করুন |
| সার্ভার চালু হচ্ছে না | পোর্টের সংঘাত বা অনুপস্থিত নির্ভরতা আছে কি না যাচাই করুন |
| CORS ত্রুটি | ক্রস-অরিজিন অনুরোধের জন্য সঠিক CORS হেডার কনফিগার করুন |
| প্রমাণীকরণ-সংক্রান্ত সমস্যা | টোকেনের বৈধতা ও অনুমতি যাচাই করুন |

## স্থানীয় উন্নয়ন

স্থানীয় উন্নয়নের ক্ষেত্রে, একটি ক্লায়েন্ট সার্ভারকে সাবপ্রসেস হিসেবে চালু করতে পারে এবং
স্ট্যান্ডার্ড ইনপুট ও আউটপুটের মাধ্যমে বার্তা বিনিময় করতে পারে (stdio)।
[TypeScript সমাধানটি](./solution/typescript/README.md) এটি কীভাবে তৈরি করতে হয় তা ব্যাখ্যা করে
এবং চালাতে হয়। এটি stdin-এ MCP বার্তার জন্য অপেক্ষা করে এবং কোনো HTTP পোর্ট খোলে না;
ব্রাউজারের URL দিয়ে এতে সংযোগ করার চেষ্টা করবেন না।

## আপনার প্রথম MCP সার্ভার তৈরি

আমরা [মূল ধারণাগুলো](../../01-CoreConcepts/README.md) আগের পাঠে আলোচনা করেছি, এবার সেই জ্ঞান কাজে লাগানোর সময়।

### সার্ভার কী করতে পারে

কোড লেখা শুরু করার আগে, সার্ভার কী করতে পারে তা একবার মনে করে নেওয়া যাক:

উদাহরণস্বরূপ, একটি MCP সার্ভার পারে:

- স্থানীয় ফাইল ও ডেটাবেসে প্রবেশ করতে
- দূরবর্তী API-তে সংযোগ করতে
- গণনা সম্পাদন করতে
- অন্যান্য টুল ও সেবার সঙ্গে একীভূত হতে
- মিথস্ক্রিয়ার জন্য একটি ইউজার ইন্টারফেস দিতে

দারুণ, এখন যেহেতু আমরা জানি সার্ভার দিয়ে কী করা যায়, চলুন কোড লেখা শুরু করি।

## অনুশীলন: একটি সার্ভার তৈরি

একটি ভাষা বেছে নিয়ে প্রতিটি ধাপে সেই ভাষার অংশ অনুসরণ করুন। সার্ভার তৈরি করতে:

- MCP SDK ইনস্টল করুন।
- একটি প্রজেক্ট তৈরি করে তার কাঠামো সেট আপ করুন।
- সার্ভারের কোড লিখুন।
- সার্ভার পরীক্ষা করুন।

### -১- প্রজেক্ট তৈরি

#### TypeScript

চেক-ইন করা [TypeScript সমাধানটি](solution/typescript/README.md)ব্যবহার করুন, অথবা একটি নতুন ES module প্রজেক্ট তৈরি করুন:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Java-এর জন্য একটি Spring Boot প্রজেক্ট তৈরি করুন:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

zip ফাইলটি এক্সট্র্যাক্ট করুন:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

নিচের সম্পূর্ণ কনফিগারেশনটি আপনার *pom.xml* ফাইলে যোগ করুন:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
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

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

চেক-ইন করা নমুনাটিতে Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 এবং Java 25 ব্যবহৃত হয়েছে। কোনো snapshot বা milestone রিপোজিটরির প্রয়োজন নেই।

স্বয়ংসম্পূর্ণ আধুনিক প্রোটোকলটি নির্বাচন করুন, যা পরিবেশিত হয় `/mcp`এ,
*src/main/resources/application.properties*. কোনো ট্রান্সপোর্টের
ডিফল্টের ওপর নির্ভর করবেন না বা পুরোনো সেশন-ভিত্তিক Streamable HTTP মোড ব্যবহার করবেন না:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

স্থানীয় HTTP সার্ভারের জন্য, চেক-ইন করা
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
আপনার প্রজেক্টে একই প্যাকেজ-পাথে কপি করুন। এটি লুপব্যাক অ্যাক্সেসের জন্য Host ও Origin হেডার যাচাই করে।
সার্ভারটি একটি স্থানীয় উদাহরণ, সুরক্ষিত দূরবর্তী
ডিপ্লয়মেন্ট নয়।

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -২- নির্ভরতা যোগ করুন

এখন আপনার প্রজেক্ট তৈরি হয়ে গেছে, পরের ধাপে নির্ভরতাগুলো যোগ করা যাক:

#### TypeScript

Node.js 26.14.0 LTS ব্যবহার করুন। বিভক্ত SDK ইনস্টল করুন, পুরোনো একক প্যাকেজটি নয়:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

macOS বা Linux-এ, পরিবেশটি সক্রিয় করুন `source venv/bin/activate`
এর পরিবর্তে।

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -৩- প্রজেক্ট ফাইল তৈরি করুন

#### TypeScript

এই [সমাধান প্যাকেজে](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) পুনরুৎপাদনযোগ্য lockfile ও build script রয়েছে। এর `tsconfig.json`ব্যবহার করুন, তৈরি করুন `src/index.ts`এবং build করুন `npm run build`.

#### Python

আপনার এডিটরে *server.py* নামের একটি ফাইল তৈরি করুন।

#### .NET

প্রয়োজনীয় NuGet প্যাকেজ ইনস্টল করুন (এই পাঠে .NET 10 SDK ব্যবহার করা হয়েছে):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot প্রজেক্টের জন্য, প্রজেক্টের কাঠামো স্বয়ংক্রিয়ভাবে তৈরি হয়।

#### Rust

Rust-এর ক্ষেত্রে, একটি *src/main.rs* ফাইল ডিফল্টভাবে তৈরি হয়, যখন আপনি চালান `cargo init`। ফাইলটি খুলে ডিফল্ট কোড মুছে ফেলুন।

### -৪- সার্ভার কোড তৈরি করুন

#### TypeScript

আধুনিক সার্ভার ও সার্ভিং এন্ট্রি ইমপোর্ট করুন। একটি ফ্যাক্টরিতে নিবন্ধনগুলো রাখুন; সার্ভিং এন্ট্রি আবিষ্কার, প্রতি-অনুরোধের মেটাডেটা এবং ওয়্যার ফলাফলের ক্ষেত্র যোগ করে।

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Java-এর জন্য মূল সার্ভার উপাদানগুলো তৈরি করুন। প্রথমে, মূল অ্যাপ্লিকেশন ক্লাসটি পরিবর্তন করুন:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

ক্যালকুলেটর সার্ভিস তৈরি করুন *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>ঐচ্ছিক Java ডায়াগনস্টিক উপাদান</summary>

এই সংযোজনগুলো সার্ভারকে
প্রোডাকশনের জন্য সুরক্ষিত করে না; দূরবর্তী ডিপ্লয়মেন্টের জন্য অতিরিক্ত নিয়ন্ত্রণ প্রয়োজন।

একটি স্টার্টআপ কনফিগারেশন তৈরি করুন *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

একটি হেলথ কন্ট্রোলার তৈরি করুন *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

একটি এক্সেপশন হ্যান্ডলার তৈরি করুন *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

একটি কাস্টম ব্যানার তৈরি করুন *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

নিচের কোডটি *src/main.rs* ফাইলের শুরুতে যোগ করুন। এটি আপনার MCP সার্ভারের জন্য প্রয়োজনীয় লাইব্রেরি ও মডিউল ইমপোর্ট করে।

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

ক্যালকুলেটর সার্ভারটি হবে এমন একটি সাধারণ সার্ভার, যা দুটি সংখ্যা যোগ করতে পারে। ক্যালকুলেটর অনুরোধটি উপস্থাপন করার জন্য একটি struct তৈরি করি।

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

এরপর, ক্যালকুলেটর সার্ভারটি উপস্থাপন করার জন্য একটি struct তৈরি করুন। এই struct-এ টুল রাউটার থাকবে, যা টুল নিবন্ধন করতে ব্যবহৃত হয়।

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

এখন, আমরা `Calculator` struct বাস্তবায়ন করে সার্ভারের একটি নতুন ইনস্ট্যান্স তৈরি করতে এবং সার্ভারের তথ্য দেওয়ার জন্য সার্ভার হ্যান্ডলার বাস্তবায়ন করতে পারি।

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

সবশেষে, সার্ভার চালু করার জন্য আমাদের main ফাংশনটি বাস্তবায়ন করতে হবে। এই ফাংশনটি `Calculator` struct-এর একটি ইনস্ট্যান্স তৈরি করবে এবং স্ট্যান্ডার্ড ইনপুট/আউটপুটের মাধ্যমে এটি পরিবেশন করবে।

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

সার্ভারটি এখন নিজের সম্পর্কে প্রাথমিক তথ্য দিতে প্রস্তুত। এরপর, যোগ করার জন্য একটি টুল যোগ করব।

### -৫- একটি টুল ও একটি রিসোর্স যোগ করা

নিচের কোডটি যোগ করে একটি টুল ও একটি রিসোর্স যোগ করুন:

#### TypeScript

ফ্যাক্টরির ভেতরে, সম্পূর্ণ স্কিমাসহ একটি টুল এবং একটি রিসোর্স টেমপ্লেট নিবন্ধন করুন:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

টুলের ফলাফলে থাকে `content`; রিসোর্সের ফলাফলে থাকে `contents`। SDK যোগ করে `resultType: "complete"` ওয়্যার সীমানায়।

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

পূর্ববর্তী কোডে আমরা:

- একটি টুল সংজ্ঞায়িত করেছি `add` যা প্যারামিটার নেয় `a` এবং `b`—দুটিই পূর্ণসংখ্যা।
- নামে একটি রিসোর্স তৈরি করেছি `greeting` যা প্যারামিটার নেয় `name`.

#### .NET

এটি আপনার Program.cs ফাইলে যোগ করুন:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

আগের ধাপে টুলগুলো ইতিমধ্যেই তৈরি করা হয়েছে।

#### Rust

এর ভেতরে একটি নতুন টুল যোগ করুন `impl Calculator` ব্লকে:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -৬- চূড়ান্ত কোড

সার্ভারটি চালু করার জন্য প্রয়োজনীয় শেষ কোডটুকু যোগ করি:

#### TypeScript

পুরোনো সংযোগ হাতে যুক্ত না করে ফ্যাক্টরিটিকে পরিবেশন করুন। সম্পূর্ণ `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

নিচের বিষয়বস্তু দিয়ে একটি Program.cs ফাইল তৈরি করুন:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

আপনার সম্পূর্ণ প্রধান অ্যাপ্লিকেশন ক্লাসটি এমন দেখতে হওয়া উচিত:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust সার্ভারের চূড়ান্ত কোডটি এমন দেখতে হওয়া উচিত:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -৭- সার্ভারটি পরীক্ষা করা

নিচের কমান্ডটি দিয়ে সার্ভারটি চালু করুন:

#### TypeScript

ক্লায়েন্ট সংযোগ করার আগে বিল্ড করুন:

```sh
npm run build
```

`npm start` stdin-এ JSON-RPC-এর জন্য অপেক্ষা করে। ক্লায়েন্ট বা Inspector সাধারণত নিজেই এই প্রসেসটি চালু করে।

#### Python

```sh
mcp run server.py
```

সার্ভারটি stdio-র মাধ্যমে ক্লায়েন্টের জন্য অপেক্ষা করে। চালু করার আগে Ctrl+C দিয়ে এটি থামান
Inspector, যা নিজস্ব সার্ভার প্রসেস চালু করে।

#### .NET

প্রজেক্ট ডিরেক্টরি থেকে:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

সার্ভারটি ফরম্যাট ও চালানোর জন্য নিচের কমান্ডগুলো চালান:

```sh
cargo fmt
cargo run
```

### -৮- Inspector ব্যবহার করে চালানো

Inspector একটি দারুণ টুল, যা আপনার সার্ভার চালু করতে পারে এবং এর সঙ্গে মিথস্ক্রিয়া করতে দেয়, যাতে এটি কাজ করছে কি না পরীক্ষা করতে পারেন। চলুন, এটি চালু করি:

> [!NOTE]
> "command" ক্ষেত্রে এটি ভিন্ন দেখাতে পারে, কারণ এতে আপনার নির্দিষ্ট রানটাইমে সার্ভার চালানোর কমান্ডটি থাকে/

#### TypeScript

আধুনিক ডিসকভারি চালু রেখে Inspector 2.18.0 চালান:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

প্রোটোকল যুগ নির্বাচন করুন **আধুনিক** Inspector UI-তেও। একজন ক্লায়েন্টকে অবশ্যই নির্দিষ্ট করে দিতে হবে `2026-07-28`; SDK ক্লায়েন্টের ডিফল্ট হলো লেগ্যাসি।

#### Python

যে ডিরেক্টরিতে `server.py`রয়েছে, সেখান থেকে নির্দিষ্ট Inspector চালু করুন:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

আপনি যদি এমন কোনো টুল বা IDE ব্যবহার করেন, যেখানে স্ক্রিপ্ট চালানোর কমান্ড ও আর্গুমেন্ট কনফিগার করা যায়, 
তাহলে নিশ্চিত করুন যে `python` সেট করা আছে `Command` ক্ষেত্রে এবং `server.py` হিসেবে `Arguments`। এতে স্ক্রিপ্টটি সঠিকভাবে চলে।

#### .NET

প্রজেক্ট ডিরেক্টরি থেকে:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

আপনার ক্যালকুলেটর সার্ভারটি চলছে কি না নিশ্চিত করুন, তারপর Inspector চালু করুন:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector-এর ওয়েব ইন্টারফেসে:

1. পরিবহনের ধরন হিসেবে "Streamable HTTP" নির্বাচন করুন
2. URL সেট করুন: `http://127.0.0.1:8080/mcp`
3. "Connect"-এ ক্লিক করুন

পুরোনো Inspector 0.10.2-এর নিচের স্ক্রিনশটে একটি টুলের ফলাফল দেখানো হয়েছে। এটি
অপ্রচলিত HTTP+SSE পরিবহন দেখায়, উপরে দেখানো বর্তমান Java সেটআপ নয়।

![Inspector 0.10.2-এ লেগ্যাসি HTTP+SSE-এর মাধ্যমে ভাগের ফলাফল দেখানো হয়েছে।](../../../../translated_images/bn/tool.163d33e3ee307e20.webp)

এরপর, সার্ভারের সঙ্গে মিথস্ক্রিয়া করুন।

পরের দুটি স্ক্রিনশটে ভিন্ন একটি stdio সার্ভারসহ Inspector 0.8.0 দেখানো হয়েছে।
এগুলো শুধু সংযোগের অবস্থা দেখায়, Java কনফিগারেশন বা
বর্তমান Inspector বিন্যাস নয়।

![Inspector 0.8.0-এ সংযোগ বিচ্ছিন্ন stdio সার্ভার এবং Connect বোতাম দেখানো হয়েছে।](../../../../translated_images/bn/connect.141db0b2bd05f096.webp)

1. সার্ভারে সংযোগ করুন। নিচের পুরোনো স্ক্রিনশটে সবুজ
   **সংযুক্ত** সূচকটি দেখা যাচ্ছে।

   ![Inspector 0.8.0-এ সংযুক্ত stdio সার্ভার এবং সবুজ Connected সূচক দেখানো হয়েছে।](../../../../translated_images/bn/connected.73d1e042c24075d3.webp)

1. নির্বাচন করুন **Tools**, টুলগুলোর তালিকা দেখুন, নির্বাচন করুন `add`এবং প্যারামিটারের মান পূরণ করুন।

   নিচের পুরোনো stdio স্ক্রিনশটে একটি `add` ফলাফল দেখানো হয়েছে:

   ![Inspector 0.8.0-এ যোগের ইনপুট ৭ ও ৯ এবং ফলাফল ১৬ দেখানো হয়েছে।](../../../../translated_images/bn/ran-tool.a5a6ee878c1369ec.webp)

অভিনন্দন, আপনি আপনার প্রথম সার্ভার তৈরি ও চালাতে পেরেছেন!

#### Rust

MCP Inspector CLI দিয়ে Rust সার্ভার চালাতে নিচের কমান্ডটি ব্যবহার করুন:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### অফিশিয়াল SDK

MCP একাধিক ভাষার জন্য অফিসিয়াল SDK সরবরাহ করে:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft-এর সঙ্গে সহযোগিতায় রক্ষণাবেক্ষণ করা হয়
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI-এর সঙ্গে সহযোগিতায় রক্ষণাবেক্ষণ করা হয়
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - অফিসিয়াল TypeScript বাস্তবায়ন
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - অফিসিয়াল Python বাস্তবায়ন
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - অফিসিয়াল Kotlin বাস্তবায়ন
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI-এর সঙ্গে সহযোগিতায় রক্ষণাবেক্ষণ করা হয়
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - অফিসিয়াল Rust বাস্তবায়ন

## মূল বিষয়গুলো

- ভাষাভিত্তিক SDK ব্যবহার করে MCP ডেভেলপমেন্ট পরিবেশ সেট আপ করা সহজ
- MCP সার্ভার তৈরি করতে স্পষ্ট স্কিমাসহ টুল তৈরি ও নিবন্ধন করতে হয়
- নির্ভরযোগ্য MCP বাস্তবায়নের জন্য পরীক্ষা ও ডিবাগিং অপরিহার্য

## আপনার উপলব্ধি যাচাই করুন

ক্লায়েন্ট যখন সার্ভারের কোনো টুল কল করে, তখন কী ঘটে? সার্ভার টুলটির
হ্যান্ডলার চালায় এবং তার ফলাফল ক্লায়েন্টকে ফেরত দেয়। নিরাপদ হ্যান্ডলারকে অবশ্যই
এর ইনপুট যাচাই করতে হবে।

## নমুনা

- [Java ক্যালকুলেটর](../samples/java/calculator/README.md)
- [.NET ক্যালকুলেটর](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ক্যালকুলেটর](../samples/javascript/README.md)
- [TypeScript ক্যালকুলেটর](../samples/typescript/README.md)
- [Python ক্যালকুলেটর](../../../../03-GettingStarted/samples/python)
- [Rust ক্যালকুলেটর](../../../../03-GettingStarted/samples/rust)

## অ্যাসাইনমেন্ট

আপনার পছন্দের একটি টুলসহ একটি সাধারণ MCP সার্ভার তৈরি করুন:

1. আপনার পছন্দের ভাষায় টুলটি বাস্তবায়ন করুন (.NET, Java, Python, TypeScript, অথবা Rust).
2. ইনপুট প্যারামিটার ও ফেরত মান নির্ধারণ করুন।
3. সার্ভারটি প্রত্যাশামতো কাজ করছে কি না নিশ্চিত করতে Inspector টুল চালান।
4. বিভিন্ন ইনপুট দিয়ে বাস্তবায়নটি পরীক্ষা করুন।

## সমাধান

[সমাধান](./solution/README.md)

## অতিরিক্ত রিসোর্স

- [Azure-এ Model Context Protocol ব্যবহার করে এজেন্ট তৈরি করুন](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## এরপর কী

পরবর্তী: [MCP ক্লায়েন্ট দিয়ে শুরু করা](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->