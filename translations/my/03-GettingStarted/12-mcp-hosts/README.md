# လူသုံးများသော MCP Host Client များကို စတင်သတ်မှတ်ခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အစပြုသူများအတွက်၊ ရွေးချယ်နိုင်သည်။ **ခန့်မှန်းကြာချိန်:** ၄၅–၉၀ မိနစ်၊
တပ်ဆင်ချိန်မပါဝင်ပါ။ **လိုအပ်ချက်:** [သင်၏ ပထမဆုံး server](../01-first-server/README.md).

**ရွေးချယ်နိုင်သော လမ်းကြောင်း:** မှ [သင်၏ ပထမဆုံး server](../01-first-server/README.md);
ထို့နောက် [သင်ယူမှုလမ်းကြောင်းသို့ ပြန်သွားပါ](../README.md#your-learning-path).

> [!NOTE]
> ဤလမ်းညွှန်ရှိ HTTP ဥပမာများတွင် **Streamable HTTP** transport ကို အသုံးပြုပြီး၊ ၎င်းကို
> server ၏ `/mcp` endpoint (ဥပမာအားဖြင့် `http://localhost:8080/mcp`)တွင် ပေးဆောင်ထားသည်။
> ပိုဟောင်းသော HTTP+SSE transport (`/sse` endpoint) ကို MCP specification တွင် ရပ်ဆိုင်းရန် သတ်မှတ်ထားပြီး
> `2025-03-26`ပြောင်းရွှေ့မွမ်းမံခြင်း မလုပ်ရသေးသော အဟောင်း server များအတွက်သာ အသုံးပြုပါ။
> ဤ `localhost` ဥပမာများသည် စက်တွင်းအသုံးပြုရန်သာ ဖြစ်သည်။ အဝေးရှိ server များအတွက် HTTPS နှင့်
> သင့်လျော်သော အထောက်အထားစိစစ်ခြင်းနှင့် ခွင့်ပြုချက်ပေးခြင်း လိုအပ်သည်။

ဤလမ်းညွှန်တွင် လူသုံးများသော AI host
အက်ပ်များဖြင့် MCP server များကို မည်သို့ပြင်ဆင်သတ်မှတ်ပြီး အသုံးပြုရမည်ကို ဖော်ပြထားသည်။ Host တစ်ခုစီတွင် ကိုယ်ပိုင်သတ်မှတ်နည်း ရှိသည်။ ၎င်း၏
စာရွက်စာတမ်းများတွင် server ၏ protocol ဗားရှင်းနှင့် လုပ်ဆောင်ချက်များကို ပံ့ပိုးမှု ရှိမရှိ စစ်ဆေးပါ။

## သင်ယူရမည့်အရာများ

host နှင့် ၎င်း၏ MCP client များကို ခွဲခြားသိရှိရန်၊ စက်တွင်းချိတ်ဆက်မှု သို့မဟုတ် HTTP ချိတ်ဆက်မှုကို ရွေးချယ်ရန်၊
ချိတ်ဆက်ခြင်းမပြုမီ server လိုအပ်သည့် ခွင့်ပြုချက်များကို ပြန်လည်စစ်ဆေးရန်။

## MCP Host ဆိုသည်မှာ အဘယ်နည်း။

MCP **host** ဆိုသည်မှာ ချိတ်ဆက်သည့် server တစ်ခုစီအတွက် MCP client တစ်ခု ဖန်တီးပေးသော AI အက်ပ်တစ်ခု
ဖြစ်သည်။ သင်အသုံးပြုသည့် မျက်နှာပြင်မှာ host ဖြစ်ပြီး၊ client များက
ကိရိယာများနှင့် ဒေတာများ ပံ့ပိုးပေးသည့် server များနှင့် မက်ဆေ့ချ်များ ဖလှယ်သည်။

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

## ကြိုတင်လိုအပ်ချက်များ

- ချိတ်ဆက်ရန် MCP server တစ်ခု (ကြည့်ရန် [Module 3.1 - First Server](../01-first-server/README.md))
- သင့်စနစ်တွင် host အက်ပ်ကို တပ်ဆင်ထားခြင်း
- JSON ဖွဲ့စည်းသတ်မှတ်မှုဖိုင်များနှင့် အခြေခံရင်းနှီးကျွမ်းဝင်မှု

---

## ၁။ Claude Desktop

**Claude Desktop** သည် MCP ကို မူလအတိုင်း ပံ့ပိုးသည့် Anthropic ၏ တရားဝင် desktop အက်ပ်ဖြစ်သည်။

### Claude Desktop ကို တပ်ဆင်ခြင်း

1. Claude Desktop ကို [claude.ai/download](https://claude.ai/download)
2. မှ ဒေါင်းလုဒ်လုပ်ပါ။ တပ်ဆင်ပြီး Anthropic အကောင့်ဖြင့် ဝင်ပါ။

### Claude Desktop ကို ပြင်ဆင်သတ်မှတ်ခြင်း

Claude Desktop သည် MCP server များကို သတ်မှတ်ရန် JSON ဖွဲ့စည်းသတ်မှတ်မှုဖိုင်ကို အသုံးပြုသည်။
အောက်ပါလမ်းကြောင်းများနှင့် ဥပမာ server အမည်များသည် နေရာဖြည့်တန်ဖိုးများသာ ဖြစ်သည်။ ၎င်းတို့ကို
သင်တပ်ဆင်ထားသော server များအတွက် သက်ဆိုင်ရာ command များဖြင့် အစားထိုးပါ။ မလုပ်ဆောင်မီ command တစ်ခုစီကို ပြန်လည်စစ်ဆေးပါ။

**ဖွဲ့စည်းသတ်မှတ်မှုဖိုင် တည်နေရာ:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**ဖွဲ့စည်းသတ်မှတ်မှု ဥပမာ:**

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

### ဖွဲ့စည်းသတ်မှတ်မှု ရွေးချယ်စရာများ

| အကွက် | ဖော်ပြချက် | ဥပမာ |
|-------|-------------|---------|
| `command` | လုပ်ဆောင်ရန် executable | `"python"`, `"node"`, `"npx"` |
| `args` | Command-line အငြင်းအခုံများ | `["-m", "my_server"]` |
| `env` | ပတ်ဝန်းကျင် ကိန်းရှင်များ | `{"API_KEY": "xxx"}` |
| `cwd` | အလုပ်လုပ်မည့် လမ်းညွှန် | `"/path/to/server"` |

> **အဝေးရှိ server များ:** `claude_desktop_config.json` သည် စက်တွင်းရှိ (stdio)
> server များကို စတင်ပေးသည်။ Claude Desktop ကို အဝေးရှိ Streamable HTTP server နှင့် ချိတ်ဆက်ရန်
> **Settings → Connectors → Add custom connector** သို့သွားပြီး server ၏
> `https://.../mcp` URL ကို ထည့်ပါ။ ကြည့်ရန် [အဝေးရှိ MCP server များနှင့် ချိတ်ဆက်ခြင်း](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### သတ်မှတ်မှုကို စမ်းသပ်ခြင်း

1. ဖွဲ့စည်းသတ်မှတ်မှုဖိုင်ကို သိမ်းဆည်းပါ
2. Claude Desktop ကို အပြည့်အဝ ပြန်စပါ (ပိတ်ပြီး ပြန်ဖွင့်ပါ)
3. စကားဝိုင်းအသစ်တစ်ခု ဖွင့်ပါ
4. ချိတ်ဆက်ထားသော server များကို ဖော်ပြသည့် 🔌 သင်္ကေတကို ရှာပါ
5. သင့်ကိရိယာတစ်ခုကို အသုံးပြုရန် Claude ကို တောင်းဆိုစမ်းပါ

### Claude Desktop ပြဿနာဖြေရှင်းခြင်း

**Server မပေါ်လာခြင်း:**
- JSON စစ်ဆေးကိရိယာဖြင့် ဖွဲ့စည်းသတ်မှတ်မှုဖိုင်၏ syntax ကို စစ်ဆေးပါ
- command လမ်းကြောင်း မှန်ကန်ကြောင်း သေချာပါစေ
- Claude Desktop မှတ်တမ်းများကို စစ်ဆေးပါ: Help → Show Logs

**စတင်ချိန်တွင် server ပျက်သွားခြင်း:**
- သင့် server ကို terminal တွင် ဦးစွာ ကိုယ်တိုင်စမ်းသပ်ပါ
- ပတ်ဝန်းကျင် ကိန်းရှင်များကို မှန်ကန်စွာ သတ်မှတ်ထားကြောင်း စစ်ဆေးပါ
- လိုအပ်သော မှီခိုအစိတ်အပိုင်းများအားလုံး တပ်ဆင်ထားကြောင်း သေချာပါစေ

---

## ၂။ GitHub Copilot ပါသော VS Code

VS Code သည် GitHub Copilot Chat extension များမှတစ်ဆင့် MCP ကို ပံ့ပိုးသည်။

### VS Code ကြိုတင်လိုအပ်ချက်များ

1. VS Code 1.99+ တပ်ဆင်ထားခြင်း
2. GitHub Copilot extension တပ်ဆင်ထားခြင်း
3. GitHub Copilot Chat extension တပ်ဆင်ထားခြင်း

### VS Code ကို ပြင်ဆင်သတ်မှတ်ခြင်း

Copilot session အသစ်တစ်ခုအတွက် [VS Code သင်ခန်းစာ](../04-vscode/README.md)
ကို လိုက်နာပြီး Copilot ၏ မူလသတ်မှတ်မှုကို အသုံးပြုပါ။ အောက်ပါဥပမာများတွင်
ရပ်ဆိုင်းထားသော Local harness အတွက် editor က စီမံသည့် ပုံစံဟောင်းကို အသုံးပြုထားသည်။ သတ်မှတ်ချက်နှင့် ကိုက်ညီသော ရှိပြီးသား
ထည့်သွင်းချက်များကို Copilot သို့ ပေးပို့နိုင်သည်။ ကြည့်ရန် [ဖွဲ့စည်းသတ်မှတ်မှုဆိုင်ရာ ကိုးကားချက်](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
တွင် ပုံစံကွဲများနှင့် ကန့်သတ်ချက်များကို ဖော်ပြထားသည်။

**အဟောင်း workspace ဖွဲ့စည်းသတ်မှတ်မှု** (`.vscode/mcp.json`):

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

အသုံးပြုပါ `"type": "http"` Streamable HTTP transport ကို အသုံးပြုသည့် server များအတွက်၊ `"type": "sse"` HTTP+SSE transport အဟောင်းကို ဆက်လက်အသုံးပြုသည့် server များအတွက်သာ

**အဟောင်း user ဖွဲ့စည်းသတ်မှတ်မှု:** editor က စီမံသည့် user ထည့်သွင်းချက်များသည် အလားတူ
`servers` ပုံစံကို အသုံးပြုသည်။ ဥပမာ-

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

ကြည့်ရန် [VS Code တွင် MCP server များကို အသုံးပြုခြင်း](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) တွင် ရွေးချယ်စရာအားလုံးကို ကြည့်ပါ။

### VS Code တွင် MCP အသုံးပြုခြင်း

1. chat session တစ်ခုဖွင့်ပြီး **Copilot** ကို session ပစ်မှတ်အဖြစ် ရွေးပါ။
2. chat ထည့်သွင်းရန်နေရာရှိ **Configure Tools** ကို ရွေးပြီး MCP ကိရိယာများကို ကြည့်ကာ ဖွင့်ရန် သို့မဟုတ် ပိတ်ရန် ရွေးချယ်ပါ
3. သဘာဝဘာသာစကားဖြင့် ကိရိယာများကို ခေါ်သုံးပါ- "ဂဏန်းတွက်စက်ဖြင့် 25 * 48 ကို တွက်ပါ"

### VS Code ပြဿနာဖြေရှင်းခြင်း

**MCP server များ မတင်နိုင်ခြင်း:**
- အမှားမှတ်တမ်းများအတွက် Output panel → "MCP" ကို စစ်ဆေးပါ
- ဝင်းဒိုးကို ပြန်တင်ပါ: Ctrl+Shift+P → "Developer: Reload Window"
- server ကို သီးခြားစီ အရင်လုပ်ဆောင်နိုင်ကြောင်း စစ်ဆေးပါ

---

## ၃။ Cursor

**Cursor** သည် MCP ပံ့ပိုးမှုပါဝင်သော AI ကို ဦးစားပေးသည့် code editor ဖြစ်သည်။

### Cursor ကို တပ်ဆင်ခြင်း

1. Cursor ကို [cursor.com](https://cursor.com)
2. မှ ဒေါင်းလုဒ်လုပ်ပါ။ တပ်ဆင်ပြီး ဝင်ရောက်ပါ။

### Cursor ကို ပြင်ဆင်သတ်မှတ်ခြင်း

Cursor သည် Claude Desktop နှင့် ဆင်တူသော ဖွဲ့စည်းသတ်မှတ်မှုပုံစံကို အသုံးပြုသည်။

**ဖွဲ့စည်းသတ်မှတ်မှုဖိုင် တည်နေရာ:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**ဖွဲ့စည်းသတ်မှတ်မှု ဥပမာ:**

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

ဤ `github` ထည့်သွင်းချက်သည် GitHub ၏ တရားဝင် အဝေးရှိ MCP server ကို အသုံးပြုသည် ([github/github-mcp-server](https://github.com/github/github-mcp-server)); ပိုဟောင်းသော `@modelcontextprotocol/server-github` npm package ကို သိမ်းဆည်းထားပြီး ထိန်းသိမ်းမှု မရှိတော့ပါ။ `${env:GITHUB_PAT}` သည် သင့်ပတ်ဝန်းကျင်မှ GitHub ကိုယ်ပိုင် access token ကို ဖတ်ယူသဖြင့် token ကို ဖိုင်ထဲတွင် သိမ်းဆည်းမထားပါ။

### Cursor တွင် MCP အသုံးပြုခြင်း

1. Cursor ၏ AI chat ကို ဖွင့်ပါ (Ctrl+L / Cmd+L)
2. အကြံပြုချက်များတွင် MCP ကိရိယာများ အလိုအလျောက် ပေါ်လာမည်
3. ချိတ်ဆက်ထားသော server များကို အသုံးပြုပြီး လုပ်ငန်းများ လုပ်ဆောင်ရန် AI ကို တောင်းဆိုပါ

---

## ၄။ Cline

**Cline** သည် VS Code extension၊ JetBrains plugin နှင့် command-line tool အဖြစ် လုပ်ဆောင်သည့် open-source coding agent ဖြစ်သည်။ ၎င်းတို့အားလုံးသည် တူညီသော MCP ပံ့ပိုးမှုကို မျှဝေသုံးစွဲသည်။ အောက်ပါအပိုင်းများတွင် CLI ကို အသုံးပြုထားသည်။

### Cline ကို တပ်ဆင်ခြင်း

```bash
npm install -g cline
```

### Cline ကို ပြင်ဆင်သတ်မှတ်ခြင်း

ဦးစွာ ဝင်ရောက်ပါ သို့မဟုတ် model ပံ့ပိုးသူကို ပြင်ဆင်သတ်မှတ်ပါ-

```bash
cline auth
```

အပြန်အလှန်မေးမြန်းသည့် wizard ဖြင့် MCP server များကို ထည့်ပါ။ stdio server အတွက် `--` နောက်ပိုင်းရှိ အရာအားလုံးသည် command နှင့် ၎င်း၏ အငြင်းအခုံများဖြစ်သည်။ အဝေးရှိ server များအတွက် transport နှင့် URL ကို ထည့်ပါ-

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

wizard အတွက် အပြန်အလှန်လုပ်ဆောင်နိုင်သော terminal လိုအပ်သည် (TTY).

### Cline အသုံးပြုခြင်း

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

ကြည့်ရန် `cline --help` နှင့် [cline.bot](https://cline.bot) တွင် ရွေးချယ်စရာအားလုံးကို ကြည့်ပါ။

---

## ၅။ Windsurf

**Windsurf** သည် MCP ပံ့ပိုးမှုပါဝင်သော အခြား AI စွမ်းအားသုံး code editor တစ်ခုဖြစ်သည်။

### Windsurf ကို ပြင်ဆင်သတ်မှတ်ခြင်း

Windsurf သည် ယခုအခါ Devin Desktop ၏ အစိတ်အပိုင်းဖြစ်ပြီး ၎င်း၏ MCP သတ်မှတ်နည်း ပြောင်းလဲသွားသည်။ MCP server များကို `mcp_config.json` ဖိုင်တစ်ခုတွင် သတ်မှတ်နိုင်သည်။ ၎င်းဖိုင်ကို ပရောဂျက်အတွက် (repository ထဲသို့ ထည့်သွင်းနိုင်သလို) သင့်အသုံးပြုသူအတွက်လည်း ထားနိုင်သည်။ ဖိုင်တည်နေရာများနှင့် ပုံစံကို [MCP စာရွက်စာတမ်းများ](https://docs.windsurf.com/windsurf/cascade/mcp)တွင် ဖော်ပြထားသည်။ ၎င်းသည် stdio၊ Streamable HTTP နှင့် SSE transport များကို ပံ့ပိုးသည်။

---

## Transport အမျိုးအစားများ နှိုင်းယှဉ်ချက်

ပံ့ပိုးထားသော transport များနှင့် protocol
ဗားရှင်းများအတွက် host ၏ လက်ရှိစာရွက်စာတမ်းများကို စစ်ဆေးပါ။ MCP တွင် စံသတ်မှတ်ထားသော transport နှစ်မျိုးရှိသည်-

- **stdio** (standard input/နှင့် output) သည် host နှင့် ၎င်းစတင်လုပ်ဆောင်ပေးသော စက်တွင်းလုပ်ငန်းစဉ်ကို ချိတ်ဆက်ပေးသည်။
- **Streamable HTTP** သည် စက်တွင်း သို့မဟုတ် အဝေးရှိ server နှင့် ချိတ်ဆက်နိုင်သည် (endpoint သည် ပုံမှန်အားဖြင့်
  `/mcp`).

HTTP+SSE အဟောင်း (`/sse`) ကို ရပ်ဆိုင်းရန် သတ်မှတ်ထားသည်။ အချို့ host များက ၎င်းကို server အဟောင်းများအတွက် လက်ခံနေဆဲဖြစ်သော်လည်း၊ server အသစ်များသည်
Streamable HTTP ကို အသုံးပြုသင့်သည်။

---

## အဖြစ်များသော ပြဿနာများကို ဖြေရှင်းခြင်း

### Server မစတင်ခြင်း

1. **ဦးစွာ server ကို ကိုယ်တိုင် စမ်းသပ်ပါ:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **command လမ်းကြောင်းကို စစ်ဆေးပါ:**
   - ဖြစ်နိုင်ပါက absolute path များကို အသုံးပြုပါ
   - executable သည် သင့် PATH ထဲတွင် ရှိကြောင်း သေချာပါစေ

3. **မှီခိုအစိတ်အပိုင်းများကို စစ်ဆေးပါ:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server ချိတ်ဆက်သော်လည်း ကိရိယာများ အလုပ်မလုပ်ခြင်း

1. **server မှတ်တမ်းများကို စစ်ဆေးပါ** - Host အများစုတွင် မှတ်တမ်းရေးသွင်းမှု ရွေးချယ်စရာများ ရှိသည်
2. **ကိရိယာမှတ်ပုံတင်မှုကို စစ်ဆေးပါ** - စမ်းသပ်ရန် MCP Inspector ကို အသုံးပြုပါ
3. **ခွင့်ပြုချက်များကို စစ်ဆေးပါ** - အချို့ကိရိယာများသည် ဖိုင်/နှင့် ကွန်ရက် အသုံးပြုခွင့် လိုအပ်သည်

### ပတ်ဝန်းကျင် ကိန်းရှင်များ မပေးပို့နိုင်ခြင်း

- အချို့ host များသည် ပတ်ဝန်းကျင် ကိန်းရှင်များကို စစ်ထုတ်သည်
- အသုံးပြုပါ `env` ဖွဲ့စည်းသတ်မှတ်မှုအကွက်ကို တိတိကျကျ သတ်မှတ်ပါ
- ဖွဲ့စည်းသတ်မှတ်မှုဖိုင်များတွင် အရေးကြီးသော အချက်အလက်များ မထည့်ပါနှင့် (လျှို့ဝှက်အချက်အလက် စီမံခန့်ခွဲမှုကို အသုံးပြုပါ)

---

## လုံခြုံရေး အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ

1. **API key များကို ဘယ်တော့မှ commit မလုပ်ပါနှင့်** ဖွဲ့စည်းသတ်မှတ်မှုဖိုင်များထဲသို့
2. **ပတ်ဝန်းကျင် ကိန်းရှင်များကို အသုံးပြုပါ** အရေးကြီးသော အချက်အလက်များအတွက်
3. **server ခွင့်ပြုချက်များကို ကန့်သတ်ပါ** လိုအပ်သည့်အရာများအတွက်သာ
4. **server code ကို ပြန်လည်စစ်ဆေးပါ** သင့်စနစ်ကို အသုံးပြုခွင့်မပေးမီ
5. **ခွင့်ပြုစာရင်းများကို အသုံးပြုပါ** ဖိုင်စနစ်နှင့် ကွန်ရက် အသုံးပြုခွင့်အတွက်

## နားလည်မှုကို စစ်ဆေးပါ

Host တစ်ခုထဲသို့ server မထည့်မီ အဘယ်ကြောင့် ပြန်လည်စစ်ဆေးသင့်သနည်း။ Server ၏ ကိရိယာများသည် သင့်စက်ပေါ်တွင် ပေးထားသော ခွင့်ပြုချက်များကို အသုံးပြုပြီး
ဖိုင်များ သို့မဟုတ် ကွန်ရက်များကို ဝင်ရောက်ကြည့်ရှုနိုင်သည်။

## အကျဉ်းချုပ်

MCP host သည် client တစ်ခုမှတစ်ဆင့် server တစ်ခုစီနှင့် ချိတ်ဆက်သည်။ နှစ်ဖက်စလုံးက ပံ့ပိုးသော transport ကို ရွေးချယ်ပြီး
မချိတ်ဆက်မီ server ၏ ခွင့်ပြုချက်များကို ပြန်လည်စစ်ဆေးပါ။

---

## နောက်တစ်ဆင့်

ပြန်သွားရန် [သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path)သို့။ ဆက်စပ်
အကြောင်းအရာများအတွက် [MCP Inspector](../13-mcp-inspector/README.md),
[သင်၏ ပထမဆုံး server](../01-first-server/README.md)သို့မဟုတ်
[အဆင့်မြင့် အကြောင်းအရာများ](../../05-AdvancedTopics/README.md).

---

## ထပ်ဆောင်းအရင်းအမြစ်များ

- [Claude Desktop MCP စာရွက်စာတမ်းများ](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code တွင် MCP server များကို အသုံးပြုခြင်း](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP စာရွက်စာတမ်းများ](https://cursor.com/docs/context/mcp)
- [တရားဝင် MCP Server မှတ်ပုံတင်စာရင်း](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->