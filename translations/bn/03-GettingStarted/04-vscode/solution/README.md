# VS Code কনফিগারেশনের উদাহরণ

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code-এ Copilot-এর জন্য একটি স্থানীয় সার্ভার কনফিগার করুন, তারপর পুরোনো
এডিটর-পরিচালিত কনফিগারেশন ফরম্যাটের সঙ্গে তুলনা করুন।

## আপনি যা শিখবেন

একটি stdio সার্ভার যোগ করুন এবং টুল কলের ফলাফল পরীক্ষা করুন।

## পূর্বশর্ত

Copilot-সহ VS Code ব্যবহার করুন এবং [TypeScript first server](../../01-first-server/solution/typescript/README.md)
সম্পূর্ণ রিপোজিটরির ক্লোনে তৈরি করুন।

## বর্তমান Copilot সেটআপ

তৈরি করুন [TypeScript first server](../../01-first-server/solution/typescript/README.md).
Copilot সেশনে চালান **MCP: Add Server**, নির্বাচন করুন **Command (stdio)**,
এবং লিখুন `node` এর পরে তৈরি করা `build/index.js`.
এর পরম পাথ লিখুন। এর নাম দিন `hello-mcp` এবং নির্বাচন করুন **Global** > **Copilot Global**. Copilot-কে বলুন
এর `add` টুলটি ব্যবহার করে টুলের ফলাফল পরীক্ষা করতে। সম্পূর্ণ ধাপগুলোর জন্য দেখুন [পাঠটি](../README.md)
।

## পুরোনো কনফিগারেশনের উদাহরণ

নিচের কনফিগারেশনটি অবচিত
Local harness-এর একটি পুরোনো, এডিটর-পরিচালিত উদাহরণ। যোগ্য এন্ট্রিগুলো Copilot-এ পাঠানো যেতে পারে, তবে
.NET উদাহরণের Local-নির্দিষ্ট ইনপুট প্রম্পটটি পাঠানো যায় না। দেখুন
[কনফিগারেশন রেফারেন্স](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
এটি আবার ব্যবহার করার আগে।

### পুরোনো এডিটর-পরিচালিত mcp.json

রেফারেন্স হিসেবে ব্যবহার করার জন্য এখানে একটি ফাইল দেওয়া হলো, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)। এটি কপি করে `.vscode` VS Code-এ খোলা ওয়ার্কস্পেসের একটি ফোল্ডারে রাখুন।

আপনার সার্ভারের দিকে নির্দেশ করতে সার্ভার এন্ট্রিটি প্রয়োজনমতো পরিবর্তন করুন; চালানোর সম্পূর্ণ কমান্ডও এতে উল্লেখ করুন। একটি পরম পাথ ব্যবহার করুন, অথবা `${workspaceFolder}`: যেমন একটি আপেক্ষিক পাথ `build/index.js` শুধু তখনই কাজ করে, যখন খোলা ওয়ার্কস্পেসটি সার্ভারের নিজস্ব ফোল্ডার।

উপরে উল্লেখিত উদাহরণ ফাইলে সার্ভার এন্ট্রিটি এমন দেখায়। এতে ধরে নেওয়া হয়েছে যে আপনি এই রিপোজিটরিটিকে ওয়ার্কস্পেস হিসেবে খুলেছেন এবং TypeScript সার্ভারটি চালু হয়েছে [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)থেকে, তাই আগে সেই সার্ভারটি বিল্ড করুন:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

আপনাকে GitHub রিপোজিটরির রুট ডিরেক্টরিটি লিখতে হতে পারে, যা এই কমান্ড থেকে পাওয়া যায়, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js এন্ট্রিটি চালানোর সমতুল্য `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`। .NET এন্ট্রিটি এটির পরিবর্তে `${workspaceFolder}` ব্যবহার করলেও কাজ করে `${input:repository-root}` যখন আপনি রিপোজিটরিটিকে ওয়ার্কস্পেস হিসেবে খুলেছেন।

- আপনার সার্ভার ফাইল যেখানে আছে, সেই অবস্থান অনুযায়ী অথবা নির্বাচিত রানটাইম ও সার্ভারের অবস্থান অনুসারে সার্ভার চালু করতে যা প্রয়োজন, সে অনুযায়ী এই সার্ভার এন্ট্রিটি পরিবর্তন করুন।

## পুরোনো সার্ভারের বৈশিষ্ট্যগুলো ব্যবহার করুন

- ক্লিক করুন `play` আইকনে, যোগ করার পর *mcp.json* ফোল্ডারে *.vscode* ।

    দেখুন, উপলভ্য টুলের সংখ্যা বাড়ার সঙ্গে সঙ্গে টুলিং আইকনটি বদলে যায়। GitHub Copilot-এ চ্যাট ফিল্ডের ঠিক ওপরে টুলিং আইকনটি থাকে।

## পুরোনো ইন্টারফেসে একটি টুল চালান

- আপনার চ্যাট উইন্ডোতে এমন একটি প্রম্পট লিখুন, যা আপনার টুলের বর্ণনার সঙ্গে মেলে। উদাহরণস্বরূপ, টুলটি চালু করতে `add` "add 3 to 20"-এর মতো কিছু লিখুন।

    চ্যাট টেক্সট বক্সের ওপরে একটি টুল দেখতে পাবেন, যা নির্বাচন করে চালানো যায়—এই ছবির মতো:

    ![আগের চ্যাট ইন্টারফেসে add টুল চালানোর অনুমতি চাওয়া হয়েছে।](../../../../../translated_images/bn/vscode-agent.d5a0e0b897331060.webp)

    আপনার প্রম্পট আগের মতো হলে টুলটি নির্বাচন করলে "23" সংখ্যামানটি পাওয়া উচিত।

## সমস্যা সমাধান

Copilot সার্ভারটি চালু করতে না পারলে, সার্ভারটি বিল্ড করা হয়েছে কি না এবং
কনফিগার করা পরম পাথটি নির্দেশ করছে কি না তা পরীক্ষা করুন `build/index.js`.

## আপনার উপলব্ধি যাচাই করুন

কী বোঝায় `${workspaceFolder}` এডিটর-পরিচালিত উদাহরণে? এটি হলো
VS Code-এ খোলা ফোল্ডারটি, তাই সার্ভারের পাথটি ওই
ফোল্ডারের সাপেক্ষে হতে হবে। নেটিভ Copilot কনফিগারেশনে ভিন্ন ফরম্যাট ব্যবহার করা হয়।

## সারসংক্ষেপ

বর্তমান Copilot সেটআপ এবং পুরোনো এডিটর-পরিচালিত কনফিগারেশনে সার্ভার নিবন্ধনের জন্য আলাদা
ফরম্যাট ব্যবহার করা হয়।

## এরপর কী

এগিয়ে যান [stdio transport](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->