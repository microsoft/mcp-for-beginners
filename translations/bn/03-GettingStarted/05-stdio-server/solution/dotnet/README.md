# MCP stdio সার্ভার - .NET সমাধান

এই পাঠে ব্যবহার করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) সরকারি C# SDK 2.4.1।

## সংক্ষিপ্ত বিবরণ

এই সমাধানটি HTTP listener চালু না করে স্ট্যান্ডার্ড ইনপুট ও আউটপুটের মাধ্যমে যোগাযোগ করে। SDK আবিষ্কার, প্রতিটি অনুরোধের সংস্করণ ও সক্ষমতার মেটাডেটা এবং `resultType` ফিল্ড বাস্তবায়ন করে।

## আপনি যা শিখবেন

একটি stdio সার্ভার চালু করুন এবং এর চারটি টুল পরীক্ষা করুন।

## পূর্বশর্ত

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0-এর জন্য
- .NET dependency injection সম্পর্কে প্রাথমিক ধারণা
- দেখে নিন [stdio পাঠটি](../../README.md).

## সেটআপ নির্দেশনা

এই ডিরেক্টরি থেকে এই কমান্ডগুলো চালান।

### ধাপ ১: নির্ভরতা পুনরুদ্ধার করুন

```bash
dotnet restore
```

### ধাপ ২: প্রজেক্ট বিল্ড করুন

```bash
dotnet build
```

## সার্ভার চালানো

stdio সার্ভারটি পুরোনো HTTP-ভিত্তিক সার্ভারের চেয়ে ভিন্নভাবে চলে। ওয়েব সার্ভার চালু করার বদলে, এটি stdin/stdout-এর মাধ্যমে যোগাযোগ করে:

```bash
dotnet run
```

**গুরুত্বপূর্ণ**: সার্ভারটি আটকে গেছে বলে মনে হবে—এটাই স্বাভাবিক! এটি stdin থেকে JSON-RPC বার্তার অপেক্ষা করছে।
সার্ভারটি সরবরাহ করা নাম ও সংখ্যাগুলো stderr-এ লগ করে। সংবেদনশীল নয় এমন
উদাহরণ ব্যবহার করুন এবং লগ শেয়ার করার আগে দেখে নিন।

## সার্ভার পরীক্ষা করা

স্বয়ংক্রিয় পরীক্ষার জন্য, অনুসরণ করুন [.NET পরীক্ষার নির্দেশনা](../../../tests/dotnet/README.md) সম্পূর্ণ repository clone থেকে। এগুলো protocol version নির্দিষ্ট করে `2026-07-28` এবং আবিষ্কার ও চারটি টুলই পরীক্ষা করে।

### পদ্ধতি ১: MCP Inspector ব্যবহার (প্রস্তাবিত)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

এতে যা হবে:
1. আপনার সার্ভারকে subprocess হিসেবে চালু করবে
2. পরীক্ষার জন্য একটি ওয়েব ইন্টারফেস খুলবে
3. সব সার্ভার টুল ইন্টারেক্টিভভাবে পরীক্ষা করতে দেবে

### পদ্ধতি ২: সরাসরি কমান্ড লাইন থেকে পরীক্ষা

ইন্টারেক্টিভ UI না খুলে টুলগুলোর তালিকা দেখুন:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

আপনার npm registry-তে নির্দিষ্ট Inspector release না থাকলে,
[.NET পরীক্ষার নির্দেশনা](../../../tests/dotnet/README.md) কীভাবে তা
সোর্স থেকে বিল্ড করতে হয় তা ব্যাখ্যা করে। ব্যবহার করুন `--protocol-era modern` CLI-এর পুরোনো
ডিফল্ট এড়াতে।

### উপলভ্য টুল

সার্ভারটি এই টুলগুলো সরবরাহ করে:

- **add_numbers(a, b)**: দুটি সংখ্যা যোগ করুন
- **multiply_numbers(a, b)**: দুটি সংখ্যা গুণ করুন
- **get_greeting(name)**: ব্যক্তিগতকৃত শুভেচ্ছা তৈরি করুন
- **get_server_info()**: সার্ভার সম্পর্কে তথ্য নিন

C# মেথডগুলোর নাম হলো `AddNumbers`, `MultiplyNumbers`ইত্যাদি; MCP C# SDK এগুলোকে snake_casesnake_case-এ প্রকাশ করে, তাই টুল কল করার সময় এই নামগুলো ব্যবহার করুন।

### Claude Desktop দিয়ে পরীক্ষা

Claude Desktop-এর সঙ্গে এই সার্ভারটি ব্যবহার করতে, আপনার `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

আগে বিল্ড করুন এবং কম্পাইল করা DLL-এর absolute path ব্যবহার করুন, কারণ Claude
Desktop এই ফোল্ডার থেকে সার্ভার চালু করে না। এতে বিল্ডের আউটপুটও
stdio protocol stream-এর বাইরে থাকে।

## প্রজেক্টের কাঠামো

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## ট্রান্সপোর্ট নির্বাচন

এই console application ব্যবহার করে `Host.CreateApplicationBuilder()` এবং `WithStdioServerTransport()`। নেটওয়ার্ক সার্ভিসের জন্য আলাদা [Streamable HTTP নমুনাটি](../../../06-http-streaming/solution/dotnet/README.md)ব্যবহার করুন, যা ASP.NET Core এবং `app.MapMcp()`.

**পুরোনো পদ্ধতি সম্পর্কে নোট:** HTTP+SSE অবচিত। Streamable HTTP এখনও সমর্থিত; এটি অবচিত HTTP+SSE পদ্ধতির মতো একই ট্রান্সপোর্ট নয়।

## ডেভেলপমেন্টের বৈশিষ্ট্য

- **Dependency Injection**: সার্ভিস ও logging-এর জন্য পূর্ণাঙ্গ DI সমর্থন
- **Structured Logging**: ব্যবহার করে stderr-এ যথাযথ logging `ILogger<T>`
- **Tool Attributes**: পরিষ্কার tool সংজ্ঞা, ব্যবহার করে `[McpServerTool]` attributes
- **Async সমর্থন**: সব টুল async operation সমর্থন করে
- **ত্রুটি সামলানো**: ত্রুটি যথাযথভাবে সামলানো ও logging

## ডেভেলপমেন্টের পরামর্শ

- ব্যবহার করুন `ILogger` logging-এর জন্য (সরাসরি stdout-এ কখনো লিখবেন না)
- বিল্ড করুন `dotnet build` পরীক্ষার আগে
- দৃশ্যমানভাবে ডিবাগ করার জন্য Inspector দিয়ে পরীক্ষা করুন
- সব logging stderr-এ যায়: `Program.cs` নির্ধারণ করে `LogToStandardErrorThreshold = LogLevel.Trace` console logger-এ, যার ডিফল্ট গন্তব্য stdout
- সার্ভারটি নিরাপদভাবে বন্ধ হওয়ার সংকেত সামলায়

এই সমাধানটি .NET এবং বর্তমান MCP specification ব্যবহার করে stdio transport প্রদর্শন করে
।

## সমস্যা সমাধান

Inspector সার্ভার চালু করতে না পারলে, পরীক্ষা করুন যে `dotnet build` সম্পন্ন হয়েছে এবং
কম্পাইল করা DLL-টি উপরে দেখানো পাথে আছে।

## আপনার বোঝাপড়া যাচাই করুন

সার্ভারের লগ stderr-এ যাওয়া উচিত কেন? Stdout-এ ক্লায়েন্টের জন্য MCP বার্তা থাকে।

## সারসংক্ষেপ

সার্ভারটি HTTP port না খুলেই stdio-র মাধ্যমে tool call সামলায়।

## এরপর

এগিয়ে যান [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->