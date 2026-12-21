# مقبول MCP ہوسٹ کلائنٹس ترتیب دینا

یہ سبق ان کے لیے ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** ابتدائی؛ اختیاری۔ **منصوبہ بندی کا تخمینہ:** 45–90 منٹ، اس کے علاوہ
سیٹ اپ۔ **ضروری پیشگی معلومات:** [آپ کا پہلا سرور](../01-first-server/README.md).

**اختیاری راستہ:** سے [آپ کا پہلا سرور](../01-first-server/README.md);
پھر واپس جائیں [سیکھنے کے راستے پر](../README.md#your-learning-path).

> [!NOTE]
> اس رہنما میں HTTP کی مثالیں استعمال کرتی ہیں **Streamable HTTP** ٹرانسپورٹ، جو یہاں دستیاب ہے
> سرور کے `/mcp` اینڈپوائنٹ (مثلاً `http://localhost:8080/mcp`).
> پرانا HTTP+SSE ٹرانسپورٹ (`/sse` اینڈپوائنٹ) MCP کی تفصیلات میں متروک قرار دیا گیا تھا
> `2025-03-26`؛ اسے صرف ان پرانے سرورز کے لیے استعمال کریں جنہوں نے ابھی تک منتقلی نہیں کی۔
> یہ `localhost` مثالیں صرف مقامی ہیں۔ ریموٹ سرورز کے لیے HTTPS اور
> مناسب توثیق اور اجازت درکار ہیں۔

یہ رہنما بتاتا ہے کہ مقبول AI ہوسٹ ایپلی کیشنز کے ساتھ MCP سرورز کو کیسے ترتیب دیا اور استعمال کیا جائے۔
ہر ہوسٹ کا اپنا ترتیب دینے کا طریقہ ہوتا ہے۔ اس کی
دستاویزات میں سرور کے پروٹوکول کے ورژن اور خصوصیات کی معاونت دیکھیں۔

## آپ کیا سیکھیں گے

ہوسٹ اور اس کے MCP کلائنٹس کی شناخت کریں، مقامی یا HTTP کنکشن منتخب کریں، اور
کنیکٹ کرنے سے پہلے سرور کو درکار اجازتوں کا جائزہ لیں۔

## MCP ہوسٹ کیا ہے؟

ایک **MCP ہوسٹ** ایسی AI ایپلی کیشن ہے جو ہر اس
سرور کے لیے MCP کلائنٹ بناتی ہے جس سے وہ کنیکٹ ہوتی ہے۔ ہوسٹ وہ انٹرفیس ہے جسے آپ استعمال کرتے ہیں؛ کلائنٹس
سرورز کے ساتھ پیغامات کا تبادلہ کرتے ہیں، جو ٹولز اور ڈیٹا فراہم کرتے ہیں۔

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

## ضروری پیشگی معلومات

- کنیکٹ کرنے کے لیے ایک MCP سرور (دیکھیے [Module 3.1 - First Server](../01-first-server/README.md))
- آپ کے سسٹم پر ہوسٹ ایپلی کیشن انسٹال ہو
- JSON کنفیگریشن فائلوں سے بنیادی واقفیت

---

## 1. Claude Desktop

**Claude Desktop** Anthropic کی سرکاری ڈیسک ٹاپ ایپلی کیشن ہے جو مقامی طور پر MCP کو سپورٹ کرتی ہے۔

### Claude Desktop انسٹال کریں

1. یہاں سے Claude Desktop ڈاؤن لوڈ کریں [claude.ai/ڈاؤن لوڈ](https://claude.ai/download)
2. انسٹال کریں اور اپنے Anthropic اکاؤنٹ سے سائن ان کریں

### Claude Desktop ترتیب دیں

Claude Desktop، MCP سرورز کی وضاحت کے لیے JSON کنفیگریشن فائل استعمال کرتا ہے۔
ذیل میں دیے گئے راستے اور سرور کے نام محض مثالیں ہیں؛ انہیں
اپنے انسٹال کردہ سرورز کے کمانڈز سے بدلیں۔ چلانے سے پہلے ہر کمانڈ کا جائزہ لیں۔

**کنفیگریشن فائل کا مقام:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**کنفیگریشن کی مثال:**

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

### کنفیگریشن کے اختیارات

| فیلڈ | تفصیل | مثال |
|-------|-------------|---------|
| `command` | چلانے کے لیے قابلِ عمل فائل | `"python"`, `"node"`, `"npx"` |
| `args` | کمانڈ لائن کے دلائل | `["-m", "my_server"]` |
| `env` | ماحولیاتی متغیرات | `{"API_KEY": "xxx"}` |
| `cwd` | کام کرنے کی ڈائریکٹری | `"/path/to/server"` |

> **ریموٹ سرورز:** `claude_desktop_config.json` مقامی (stdio)
> سرورز چلاتا ہے۔ Claude Desktop کو ریموٹ Streamable HTTP سرور سے کنیکٹ کرنے کے لیے کھولیں
> **Settings → Connectors → Add custom connector** اور سرور کا
> `https://.../mcp` URL درج کریں۔ دیکھیے [ریموٹ MCP سرورز سے کنیکٹ کریں](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### اپنے سیٹ اپ کی جانچ کریں

1. کنفیگریشن فائل محفوظ کریں
2. Claude Desktop کو مکمل طور پر دوبارہ شروع کریں (بند کرکے دوبارہ کھولیں)
3. ایک نئی گفتگو کھولیں
4. 🔌 آئیکن تلاش کریں جو کنیکٹ شدہ سرورز کی نشاندہی کرتا ہے
5. Claude سے اپنے کسی ٹول کو استعمال کرنے کی درخواست کریں

### Claude Desktop کے مسائل کا حل

**سرور دکھائی نہیں دے رہا:**
- JSON ویلیڈیٹر سے کنفیگریشن فائل کے نحو کی جانچ کریں
- یقینی بنائیں کہ کمانڈ کا راستہ درست ہے
- Claude Desktop کے لاگز دیکھیں: Help → Show Logs

**آغاز پر سرور کریش ہو جاتا ہے:**
- پہلے ٹرمینل میں اپنے سرور کو دستی طور پر آزمائیں
- جانچیں کہ ماحولیاتی متغیرات درست طور پر سیٹ ہیں
- یقینی بنائیں کہ تمام انحصارات انسٹال ہیں

---

## 2. VS Code مع GitHub Copilot

VS Code، GitHub Copilot Chat ایکسٹینشنز کے ذریعے MCP کو سپورٹ کرتا ہے۔

### VS Code کے لیے ضروریات

1. VS Code 1.99+ انسٹال ہو
2. GitHub Copilot ایکسٹینشن انسٹال ہو
3. GitHub Copilot Chat ایکسٹینشن انسٹال ہو

### VS Code ترتیب دیں

نئے Copilot سیشن کے لیے، [VS Code کا سبق](../04-vscode/README.md)
پر عمل کریں اور مقامی Copilot کنفیگریشن استعمال کریں۔ ذیل کی مثالیں پرانا
ایڈیٹر کے زیرِ انتظام فارمیٹ استعمال کرتی ہیں، جو متروک Local harness کے لیے ہے؛ اہل موجودہ
اندراجات Copilot کو بھیجے جا سکتے ہیں۔ دیکھیے [کنفیگریشن کا حوالہ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
مختلف فارمیٹس اور حدود کے لیے۔

**پرانے ورک اسپیس کی کنفیگریشن** (`.vscode/mcp.json`):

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

استعمال کریں `"type": "http"` ان سرورز کے لیے جو Streamable HTTP ٹرانسپورٹ استعمال کرتے ہیں، اور `"type": "sse"` صرف ان سرورز کے لیے جو اب بھی پرانا HTTP+SSE ٹرانسپورٹ استعمال کرتے ہیں۔

**پرانے صارف کنفیگریشن:** ایڈیٹر کے زیرِ انتظام صارف اندراجات بھی وہی
`servers` فارمیٹ استعمال کرتے ہیں، مثلاً:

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

دیکھیے [VS Code میں MCP سرورز استعمال کریں](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) تمام اختیارات کے لیے۔

### VS Code میں MCP استعمال کرنا

1. چیٹ سیشن کھولیں اور منتخب کریں **Copilot** بطور سیشن کا ہدف۔
2. منتخب کریں **Configure Tools** چیٹ ان پٹ میں تاکہ MCP ٹولز دیکھیں اور انہیں فعال یا غیر فعال کریں
3. ٹولز چلانے کے لیے عام زبان استعمال کریں: "حساب کریں 25 * 48 کیلکولیٹر استعمال کرکے"

### VS Code کے مسائل کا حل

**MCP سرورز لوڈ نہیں ہو رہے:**
- خرابی کے لاگز کے لیے Output پینل → "MCP" دیکھیں
- ونڈو دوبارہ لوڈ کریں: Ctrl+Shift+P → "Developer: Reload Window"
- پہلے تصدیق کریں کہ سرور تنہا چلتا ہے

---

## 3. Cursor

**Cursor** AI پر مرکوز کوڈ ایڈیٹر ہے جس میں MCP کی معاونت شامل ہے۔

### Cursor انسٹال کریں

1. یہاں سے Cursor ڈاؤن لوڈ کریں [cursor.com](https://cursor.com)
2. انسٹال کریں اور سائن ان کریں

### Cursor ترتیب دیں

Cursor، Claude Desktop جیسا کنفیگریشن فارمیٹ استعمال کرتا ہے۔

**کنفیگریشن فائل کا مقام:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**کنفیگریشن کی مثال:**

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

یہ `github` اندراج GitHub کا سرکاری ریموٹ MCP سرور استعمال کرتا ہے ([github/github-mcp-server](https://github.com/github/github-mcp-server))؛ پرانا `@modelcontextprotocol/server-github` npm پیکیج محفوظ شدہ اور غیر زیرِ دیکھ بھال ہے۔ `${env:GITHUB_PAT}` ماحولیاتی متغیر سے GitHub کا ذاتی رسائی ٹوکن پڑھتا ہے، اس لیے ٹوکن فائل میں محفوظ نہیں ہوتا۔

### Cursor میں MCP استعمال کرنا

1. Cursor کی AI چیٹ کھولیں (Ctrl+L / Cmd+L)
2. MCP ٹولز خودکار طور پر تجاویز میں دکھائی دیتے ہیں
3. AI سے کنیکٹ شدہ سرورز کے ذریعے کام انجام دینے کو کہیں

---

## 4. Cline

**Cline** اوپن سورس کوڈنگ ایجنٹ ہے جو VS Code ایکسٹینشن، JetBrains پلگ اِن اور کمانڈ لائن ٹول کے طور پر چلتا ہے۔ ان سب میں MCP کی معاونت یکساں ہے۔ ذیل کے حصے CLI استعمال کرتے ہیں۔

### Cline انسٹال کریں

```bash
npm install -g cline
```

### Cline ترتیب دیں

پہلے سائن ان کریں یا ماڈل فراہم کنندہ ترتیب دیں:

```bash
cline auth
```

انٹرایکٹو وزرڈ کے ذریعے MCP سرورز شامل کریں۔ stdio سرور کے لیے `--` کے بعد آنے والی ہر چیز کمانڈ اور اس کے دلائل ہیں؛ ریموٹ سرورز کے لیے ٹرانسپورٹ اور URL درکار ہیں:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

وزرڈ کو انٹرایکٹو ٹرمینل درکار ہے (TTY).

### Cline استعمال کرنا

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

دیکھیے `cline --help` اور [cline.bot](https://cline.bot) تمام اختیارات کے لیے۔

---

## 5. Windsurf

**Windsurf** ایک اور AI سے چلنے والا کوڈ ایڈیٹر ہے جس میں MCP کی معاونت ہے۔

### Windsurf ترتیب دیں

Windsurf اب Devin Desktop کا حصہ ہے، اور اس کا MCP سیٹ اپ تبدیل ہو چکا ہے۔ MCP سرورز اس `mcp_config.json` فائل میں ترتیب دیے جاتے ہیں، یا تو کسی پروجیکٹ کے لیے (جو ریپوزٹری میں شامل کی گئی ہو) یا آپ کے صارف اکاؤنٹ کے لیے۔ فائل کے مقامات اور فارمیٹ کی وضاحت [MCP کی دستاویزات](https://docs.windsurf.com/windsurf/cascade/mcp)میں ہے۔ یہ stdio، Streamable HTTP اور SSE ٹرانسپورٹس کو سپورٹ کرتا ہے۔

---

## ٹرانسپورٹ کی اقسام کا موازنہ

معاون ٹرانسپورٹس اور پروٹوکول کے بارے میں میزبان کی تازہ ترین دستاویزات دیکھیں
ورژنز۔ MCP دو معیاری ٹرانسپورٹس متعین کرتا ہے:

- **stdio** (معیاری اِن پٹ/آؤٹ پٹ) ہوسٹ کو اس کے شروع کردہ مقامی عمل سے کنیکٹ کرتا ہے۔
- **Streamable HTTP** مقامی یا ریموٹ سرور سے کنیکٹ ہو سکتا ہے (اینڈپوائنٹ عموماً
  `/mcp`).

پرانا HTTP+SSE (`/sse`) متروک ہے۔ کچھ ہوسٹس اب بھی اسے پرانے
سرورز کے لیے قبول کرتے ہیں، لیکن نئے سرورز کو Streamable HTTP استعمال کرنا چاہیے۔

---

## عام مسائل کا حل

### سرور شروع نہیں ہو رہا

1. **پہلے سرور کو دستی طور پر آزمائیں:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **کمانڈ کا راستہ دیکھیں:**
   - جہاں ممکن ہو مطلق راستے استعمال کریں
   - یقینی بنائیں کہ قابلِ عمل فائل آپ کے PATH میں موجود ہے

3. **انحصارات کی تصدیق کریں:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### سرور کنیکٹ ہے لیکن ٹولز کام نہیں کرتے

1. **سرور کے لاگز دیکھیں** - زیادہ تر ہوسٹس میں لاگنگ کے اختیارات ہوتے ہیں
2. **ٹول کی رجسٹریشن کی تصدیق کریں** - جانچ کے لیے MCP Inspector استعمال کریں
3. **اجازتیں دیکھیں** - کچھ ٹولز کو فائل یا/نیٹ ورک تک رسائی درکار ہوتی ہے

### ماحولیاتی متغیرات منتقل نہیں ہو رہے

- کچھ ہوسٹس ماحولیاتی متغیرات کو محدود کرتے ہیں
- استعمال کریں `env` کنفیگریشن فیلڈ صراحتاً
- کنفیگریشن فائلوں میں حساس معلومات نہ رکھیں (رازوں کے انتظام کا طریقہ استعمال کریں)

---

## سیکیورٹی کے بہترین طریقے

1. **API کیز کبھی بھی کمٹ نہ کریں** کنفیگریشن فائلوں میں
2. **ماحولیاتی متغیرات استعمال کریں** حساس معلومات کے لیے
3. **سرور کی اجازتیں محدود رکھیں** صرف ضرورت کے مطابق
4. **سرور کے کوڈ کا جائزہ لیں** اپنے سسٹم تک رسائی دینے سے پہلے
5. **اجازت شدہ فہرستیں استعمال کریں** فائل سسٹم اور نیٹ ورک تک رسائی کے لیے

## اپنی سمجھ کو جانچیں

سرور کو ہوسٹ میں شامل کرنے سے پہلے اس کا جائزہ کیوں لیں؟ سرور کے ٹولز ان
فائلوں یا نیٹ ورکس تک ان اجازتوں سے رسائی حاصل کر سکتے ہیں جو آپ کی مشین پر دی گئی ہیں۔

## خلاصہ

ایک MCP ہوسٹ ہر سرور سے کلائنٹ کے ذریعے کنیکٹ ہوتا ہے۔ ایسا ٹرانسپورٹ منتخب کریں
جس کی دونوں جانب معاونت ہو، اور کنیکٹ کرنے سے پہلے سرور کی اجازتوں کا جائزہ لیں۔

---

## اگلا مرحلہ

واپس جائیں [سیکھنے کے راستے پر](../README.md#your-learning-path). متعلقہ
مواد کے لیے دیکھیے [MCP Inspector](../13-mcp-inspector/README.md),
[آپ کا پہلا سرور](../01-first-server/README.md)، یا
[اعلیٰ موضوعات](../../05-AdvancedTopics/README.md).

---

## اضافی وسائل

- [Claude Desktop MCP دستاویزات](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code میں MCP سرورز استعمال کریں](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP دستاویزات](https://cursor.com/docs/context/mcp)
- [سرکاری MCP سرورز کی رجسٹری](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->