# জনপ্রিয় MCP হোস্ট ক্লায়েন্ট সেটআপ

এই পাঠে ব্যবহৃত হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** শিক্ষানবিশ; ঐচ্ছিক। **পরিকল্পিত সময়:** ৪৫–৯০ মিনিট, বাদে
সেটআপ। **পূর্বশর্ত:** [আপনার প্রথম সার্ভার](../01-first-server/README.md).

**ঐচ্ছিক পথ:** শুরু করুন [আপনার প্রথম সার্ভার](../01-first-server/README.md);
তারপর ফিরে যান [শেখার পথে](../README.md#your-learning-path).

> [!NOTE]
> এই নির্দেশিকার HTTP উদাহরণগুলোতে ব্যবহৃত হয়েছে **Streamable HTTP** ট্রান্সপোর্ট, যা চালু থাকে
> সার্ভারের `/mcp` এন্ডপয়েন্টে (উদাহরণস্বরূপ `http://localhost:8080/mcp`)।
> পুরোনো HTTP+SSE ট্রান্সপোর্টের (`/sse` এন্ডপয়েন্ট) MCP স্পেকে অবচিত হয়েছে
> `2025-03-26`; কেবল সেই পুরোনো সার্ভারগুলোর জন্য এটি ব্যবহার করুন, যেগুলো এখনো স্থানান্তরিত হয়নি।
> এই `localhost` উদাহরণগুলো কেবল স্থানীয় ব্যবহারের জন্য। দূরবর্তী সার্ভারের HTTPS এবং
> যথাযথ প্রমাণীকরণ ও অনুমোদন প্রয়োজন।

এই নির্দেশিকায় জনপ্রিয় AI হোস্ট
অ্যাপ্লিকেশনগুলোর সঙ্গে MCP সার্ভার কীভাবে কনফিগার ও ব্যবহার করতে হয় তা আলোচনা করা হয়েছে। প্রতিটি হোস্টের কনফিগারেশন পদ্ধতি আলাদা। সার্ভারের প্রোটোকল সংস্করণ ও বৈশিষ্ট্য সমর্থনের জন্য এর
ডকুমেন্টেশন দেখুন।

## আপনি যা শিখবেন

একটি হোস্ট ও তার MCP ক্লায়েন্ট শনাক্ত করা, স্থানীয় বা HTTP সংযোগ বেছে নেওয়া এবং
সংযোগের আগে সার্ভারের প্রয়োজনীয় অনুমতিগুলো পর্যালোচনা করা।

## MCP হোস্ট কী?

একটি **MCP হোস্ট** হলো এমন একটি AI অ্যাপ্লিকেশন, যা সংযুক্ত প্রতিটি
সার্ভারের জন্য MCP ক্লায়েন্ট তৈরি করে। হোস্ট হলো আপনার ব্যবহৃত ইন্টারফেস; ক্লায়েন্টগুলো
সার্ভারের সঙ্গে বার্তা বিনিময় করে, আর সার্ভারগুলো টুল ও ডেটা সরবরাহ করে।

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## পূর্বশর্ত

- সংযোগ করার জন্য একটি MCP সার্ভার (দেখুন [মডিউল ৩.১ - প্রথম সার্ভার](../01-first-server/README.md))
- আপনার সিস্টেমে ইনস্টল করা হোস্ট অ্যাপ্লিকেশন
- JSON কনফিগারেশন ফাইল সম্পর্কে প্রাথমিক ধারণা

---

## ১. Claude Desktop

**Claude Desktop** হলো Anthropic-এর আনুষ্ঠানিক ডেস্কটপ অ্যাপ্লিকেশন, যা স্বাভাবিকভাবেই MCP সমর্থন করে।

### Claude Desktop ইনস্টল করুন

1. এখান থেকে Claude Desktop ডাউনলোড করুন [claude.ai/ডাউনলোড](https://claude.ai/download)
2. ইনস্টল করুন এবং আপনার Anthropic অ্যাকাউন্ট দিয়ে সাইন ইন করুন

### Claude Desktop কনফিগার করুন

MCP সার্ভার নির্ধারণ করতে Claude Desktop একটি JSON কনফিগারেশন ফাইল ব্যবহার করে।
নিচের পাথ ও সার্ভারের উদাহরণ নামগুলো নমুনা মাত্র; এগুলোর জায়গায়
আপনার ইনস্টল করা সার্ভারের কমান্ড বসান। চালানোর আগে প্রতিটি কমান্ড পর্যালোচনা করুন।

**কনফিগারেশন ফাইলের অবস্থান:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**কনফিগারেশনের উদাহরণ:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### কনফিগারেশন বিকল্প

| ক্ষেত্র | বিবরণ | উদাহরণ |
|-------|-------------|---------|
| `command` | যে এক্সিকিউটেবলটি চালাতে হবে | `"python"`, `"node"`, `"npx"` |
| `args` | কমান্ড-লাইন আর্গুমেন্ট | `["-m", "my_server"]` |
| `env` | এনভায়রনমেন্ট ভেরিয়েবল | `{"API_KEY": "xxx"}` |
| `cwd` | কার্যকরী ডিরেক্টরি | `"/path/to/server"` |

> **দূরবর্তী সার্ভার:** `claude_desktop_config.json` স্থানীয় (stdio)
> সার্ভার চালু করে। Claude Desktop-কে দূরবর্তী Streamable HTTP সার্ভারের সঙ্গে সংযোগ করতে, খুলুন
> **সেটিংস → কানেক্টর → কাস্টম কানেক্টর যোগ করুন** এবং সার্ভারের
> `https://.../mcp` URL লিখুন। দেখুন [দূরবর্তী MCP সার্ভারের সঙ্গে সংযোগ](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### সেটআপ পরীক্ষা করুন

1. কনফিগারেশন ফাইলটি সংরক্ষণ করুন
2. Claude Desktop পুরোপুরি পুনরায় চালু করুন (বন্ধ করে আবার খুলুন)
3. একটি নতুন কথোপকথন খুলুন
4. সংযুক্ত সার্ভার নির্দেশকারী 🔌 আইকনটি খুঁজুন
5. Claude-কে আপনার কোনো একটি টুল ব্যবহার করতে বলুন

### Claude Desktop-এর সমস্যা সমাধান

**সার্ভার দেখা যাচ্ছে না:**
- JSON ভ্যালিডেটর দিয়ে কনফিগারেশন ফাইলের সিনট্যাক্স পরীক্ষা করুন
- কমান্ডের পাথ সঠিক কি না নিশ্চিত করুন
- Claude Desktop-এর লগ দেখুন: সহায়তা → লগ দেখান

**শুরু করার সময় সার্ভার ক্র্যাশ করে:**
- আগে টার্মিনালে নিজে সার্ভারটি পরীক্ষা করুন
- এনভায়রনমেন্ট ভেরিয়েবলগুলো সঠিকভাবে সেট করা আছে কি না দেখুন
- সব নির্ভরতা ইনস্টল করা আছে কি না নিশ্চিত করুন

---

## ২. GitHub Copilot-সহ VS Code

VS Code, GitHub Copilot Chat এক্সটেনশনের মাধ্যমে MCP সমর্থন করে।

### VS Code-এর পূর্বশর্ত

1. VS Code 1.99+ ইনস্টল করা
2. GitHub Copilot এক্সটেনশন ইনস্টল করা
3. GitHub Copilot Chat এক্সটেনশন ইনস্টল করা

### VS Code কনফিগার করুন

নতুন Copilot সেশনের জন্য অনুসরণ করুন [VS Code পাঠ](../04-vscode/README.md)
এবং নেটিভ Copilot কনফিগারেশন ব্যবহার করুন। নিচের উদাহরণগুলো পুরোনো
এডিটর-পরিচালিত বিন্যাস ব্যবহার করে, যা অবচিত Local harness-এর জন্য; যোগ্য বিদ্যমান
এন্ট্রিগুলো Copilot-এ ফরোয়ার্ড করা যায়। দেখুন [কনফিগারেশন রেফারেন্স](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
বিভিন্ন বিন্যাস ও সীমাবদ্ধতার জন্য।

**লিগ্যাসি ওয়ার্কস্পেস কনফিগারেশন** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

ব্যবহার করুন `"type": "http"` Streamable HTTP ট্রান্সপোর্ট ব্যবহার করা সার্ভারের জন্য, এবং `"type": "sse"` শুধু সেই সার্ভারগুলোর জন্য, যেগুলো এখনো লিগ্যাসি HTTP+SSE ট্রান্সপোর্ট ব্যবহার করে।

**লিগ্যাসি ব্যবহারকারী কনফিগারেশন:** এডিটর-পরিচালিত ব্যবহারকারী এন্ট্রিগুলো একই
`servers` বিন্যাস ব্যবহার করে, যেমন:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

দেখুন [VS Code-এ MCP সার্ভার ব্যবহার](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) সব বিকল্পের জন্য।

### VS Code-এ MCP ব্যবহার

1. একটি চ্যাট সেশন খুলুন এবং নির্বাচন করুন **Copilot** সেশনের লক্ষ্য হিসেবে।
2. নির্বাচন করুন **টুল কনফিগার করুন** চ্যাট ইনপুটে MCP টুলগুলো দেখতে এবং সেগুলো চালু বা বন্ধ করতে
3. টুল চালাতে স্বাভাবিক ভাষা ব্যবহার করুন: "ক্যালকুলেটর দিয়ে ২৫ * গুণ ৪৮ হিসাব করুন"

### VS Code-এর সমস্যা সমাধান

**MCP সার্ভার লোড হচ্ছে না:**
- ত্রুটির লগের জন্য আউটপুট প্যানেল → "MCP" দেখুন
- উইন্ডো রিলোড করুন: Ctrl+Shift+P → "Developer: Reload Window"
- আগে স্বতন্ত্রভাবে সার্ভারটি চলছে কি না যাচাই করুন

---

## ৩. Cursor

**Cursor** হলো MCP সমর্থনসহ AI-কেন্দ্রিক একটি কোড এডিটর।

### Cursor ইনস্টল করুন

1. এখান থেকে Cursor ডাউনলোড করুন [cursor.com](https://cursor.com)
2. ইনস্টল করে সাইন ইন করুন

### Cursor কনফিগার করুন

Cursor, Claude Desktop-এর মতোই একটি কনফিগারেশন বিন্যাস ব্যবহার করে।

**কনফিগারেশন ফাইলের অবস্থান:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**কনফিগারেশনের উদাহরণ:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

এই `github` এন্ট্রিতে GitHub-এর আনুষ্ঠানিক দূরবর্তী MCP সার্ভার ব্যবহার করা হয়েছে ([github/github-mcp-server](https://github.com/github/github-mcp-server)); পুরোনো `@modelcontextprotocol/server-github` npm প্যাকেজটি আর্কাইভ করা হয়েছে এবং এর রক্ষণাবেক্ষণ হয় না। `${env:GITHUB_PAT}` এটি আপনার পরিবেশ থেকে GitHub-এর ব্যক্তিগত অ্যাক্সেস টোকেন পড়ে, তাই টোকেনটি ফাইলে সংরক্ষিত থাকে না।

### Cursor-এ MCP ব্যবহার

1. Cursor-এর AI চ্যাট খুলুন (Ctrl+L / Cmd+L)
2. পরামর্শে MCP টুলগুলো স্বয়ংক্রিয়ভাবে দেখা যায়
3. সংযুক্ত সার্ভার ব্যবহার করে কাজ করতে AI-কে বলুন

---

## ৪. Cline

**Cline** হলো একটি ওপেন-সোর্স কোডিং এজেন্ট, যা VS Code এক্সটেনশন, JetBrains প্লাগইন এবং কমান্ড-লাইন টুল হিসেবে চলে। সবগুলোতেই একই MCP সমর্থন রয়েছে। নিচের অংশগুলোতে CLI ব্যবহার করা হয়েছে।

### Cline ইনস্টল করুন

```bash
npm install -g cline
```

### Cline কনফিগার করুন

প্রথমে সাইন ইন করুন অথবা একটি মডেল প্রোভাইডার কনফিগার করুন:

```bash
cline auth
```

ইন্টারেক্টিভ উইজার্ড ব্যবহার করে MCP সার্ভার যোগ করুন। stdio সার্ভারের জন্য, `--` -এর পরের সবকিছুই কমান্ড ও এর আর্গুমেন্ট; দূরবর্তী সার্ভারের ক্ষেত্রে ট্রান্সপোর্ট ও URL দিতে হয়:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

উইজার্ডটির জন্য একটি ইন্টারেক্টিভ টার্মিনাল দরকার (TTY).

### Cline ব্যবহার

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

দেখুন `cline --help` এবং [cline.bot](https://cline.bot) সব বিকল্পের জন্য।

---

## ৫. Windsurf

**Windsurf** হলো MCP সমর্থনসহ আরেকটি AI-চালিত কোড এডিটর।

### Windsurf কনফিগার করুন

Windsurf এখন Devin Desktop-এর অংশ, আর এর MCP সেটআপও বদলেছে। MCP সার্ভার কনফিগার করা হয় একটি `mcp_config.json` ফাইলে, যা প্রকল্পভিত্তিক হতে পারে (এবং রিপোজিটরিতে কমিট করা থাকতে পারে) অথবা ব্যবহারকারীর জন্য হতে পারে। ফাইলের অবস্থান ও বিন্যাস বর্ণনা করা হয়েছে [MCP ডকুমেন্টেশনে](https://docs.windsurf.com/windsurf/cascade/mcp)। এটি stdio, Streamable HTTP এবং SSE ট্রান্সপোর্ট সমর্থন করে।

---

## ট্রান্সপোর্টের ধরনগুলোর তুলনা

সমর্থিত ট্রান্সপোর্ট ও প্রোটোকল
সংস্করণের জন্য হোস্টের বর্তমান ডকুমেন্টেশন দেখুন। MCP-তে দুটি আদর্শ ট্রান্সপোর্ট নির্ধারিত আছে:

- **stdio** (স্ট্যান্ডার্ড ইনপুট/আউটপুট) হোস্টকে তার চালু করা স্থানীয় প্রসেসের সঙ্গে সংযুক্ত করে।
- **Streamable HTTP** স্থানীয় বা দূরবর্তী সার্ভারের সঙ্গে সংযোগ করতে পারে (এন্ডপয়েন্ট সাধারণত
  `/mcp`).

লিগ্যাসি HTTP+SSE (`/sse`) অবচিত। কিছু হোস্ট এখনো পুরোনো
সার্ভারের জন্য এটি গ্রহণ করে, তবে নতুন সার্ভারের Streamable HTTP ব্যবহার করা উচিত।

---

## সাধারণ সমস্যা সমাধান

### সার্ভার চালু হচ্ছে না

1. **আগে সার্ভারটি নিজে পরীক্ষা করুন:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **কমান্ডের পাথ পরীক্ষা করুন:**
   - সম্ভব হলে পূর্ণ পাথ ব্যবহার করুন
   - এক্সিকিউটেবলটি আপনার PATH-এ আছে কি না নিশ্চিত করুন

3. **নির্ভরতাগুলো যাচাই করুন:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### সার্ভার সংযুক্ত হয়, কিন্তু টুল কাজ করে না

1. **সার্ভারের লগ দেখুন** - বেশিরভাগ হোস্টে লগিংয়ের বিকল্প আছে
2. **টুল নিবন্ধিত হয়েছে কি না যাচাই করুন** - পরীক্ষা করতে MCP Inspector ব্যবহার করুন
3. **অনুমতিগুলো পরীক্ষা করুন** - কিছু টুলের ফাইল/ও নেটওয়ার্কে প্রবেশাধিকার লাগে

### এনভায়রনমেন্ট ভেরিয়েবল পাস করা হয় না

- কিছু হোস্ট এনভায়রনমেন্ট ভেরিয়েবল ছেঁটে দেয়
- স্পষ্টভাবে ব্যবহার করুন `env` কনফিগারেশন ক্ষেত্রটি
- কনফিগারেশন ফাইলে সংবেদনশীল তথ্য রাখা এড়িয়ে চলুন (সিক্রেট ব্যবস্থাপনা ব্যবহার করুন)

---

## নিরাপত্তার উত্তম চর্চা

1. **কখনো API কী কমিট করবেন না** কনফিগারেশন ফাইলে
2. **এনভায়রনমেন্ট ভেরিয়েবল ব্যবহার করুন** সংবেদনশীল তথ্যের জন্য
3. **সার্ভারের অনুমতি সীমিত রাখুন** শুধু প্রয়োজনীয় কাজের মধ্যে
4. **সার্ভারের কোড পর্যালোচনা করুন** আপনার সিস্টেমে প্রবেশাধিকার দেওয়ার আগে
5. **অনুমোদিত তালিকা ব্যবহার করুন** ফাইল সিস্টেম ও নেটওয়ার্কে প্রবেশাধিকারের জন্য

## আপনার বোঝাপড়া যাচাই করুন

হোস্টে যুক্ত করার আগে সার্ভার পর্যালোচনা করবেন কেন? সার্ভারের টুল আপনার কম্পিউটারে দেওয়া অনুমতি ব্যবহার করে
ফাইল বা নেটওয়ার্কে প্রবেশ করতে পারে।

## সারসংক্ষেপ

একটি MCP হোস্ট ক্লায়েন্টের মাধ্যমে প্রতিটি সার্ভারের সঙ্গে সংযোগ করে। উভয় পক্ষ সমর্থন করে এমন ট্রান্সপোর্ট বেছে নিন
এবং সংযোগ করার আগে সার্ভারের অনুমতিগুলো পর্যালোচনা করুন।

---

## এরপর কী

ফিরে যান [শেখার পথে](../README.md#your-learning-path)। সংশ্লিষ্ট
উপকরণের জন্য দেখুন [MCP Inspector](../13-mcp-inspector/README.md),
[আপনার প্রথম সার্ভার](../01-first-server/README.md)অথবা
[উন্নত বিষয়](../../05-AdvancedTopics/README.md).

---

## অতিরিক্ত রিসোর্স

- [Claude Desktop MCP ডকুমেন্টেশন](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code-এ MCP সার্ভার ব্যবহার](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP ডকুমেন্টেশন](https://cursor.com/docs/context/mcp)
- [আনুষ্ঠানিক MCP সার্ভার রেজিস্ট্রি](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->