# MCP Inspector کے ذریعے ڈیبگنگ

یہ سبق درج ذیل کے لیے ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** مبتدی۔ **متوقع وقت:** سیٹ اپ کے علاوہ 30–45 منٹ۔
**پیشگی ضرورت:** [آپ کا پہلا سرور](../01-first-server/README.md) اور
[Streamable HTTP](../06-http-streaming/README.md).

**سفر:** [پچھلا: Streamable HTTP](../06-http-streaming/README.md) |
[اگلا: MCP سیکیورٹی](../../02-Security/README.md).

> [!NOTE]
> اس گائیڈ میں نیٹ ورک کی مثالوں میں **Streamable HTTP** ٹرانسپورٹ
> (`--transport http`) اور سرور کا `/mcp` اینڈپوائنٹ استعمال ہوتا ہے۔ پرانا HTTP+SSE
> ٹرانسپورٹ (`/sse` اینڈپوائنٹ) MCP spec میں متروک قرار دیا گیا تھا `2025-03-26`؛ اسے
> `--transport sse` صرف ان پرانے سرورز کو جانچنے کے لیے استعمال کریں جنہوں نے ابھی تک منتقلی نہیں کی۔

یہ **MCP Inspector** ایک ضروری ڈیبگنگ ٹول ہے جو آپ کو مکمل AI میزبان ایپلیکیشن کی ضرورت کے بغیر، اپنے MCP سرورز کو انٹرایکٹو طور پر جانچنے اور مسائل دور کرنے دیتا ہے۔ اسے "MCP کے لیے Postman" سمجھیں—یہ درخواستیں بھیجنے، جوابات دیکھنے اور یہ سمجھنے کے لیے بصری انٹرفیس فراہم کرتا ہے کہ آپ کا سرور کیسے کام کرتا ہے۔

## آپ کیا سیکھیں گے

Inspector کو سرور سے جوڑیں، اس کے ٹولز اور جوابات کا معائنہ کریں، اور خرابی کی
تفصیلات سے درخواست کے مسائل دور کریں۔

## MCP Inspector کیوں استعمال کریں؟

MCP سرورز بناتے وقت، آپ کو اکثر ان مسائل کا سامنا ہوگا:

- **"کیا میرا سرور چل بھی رہا ہے?"** - Inspector کنکشن کی حالت دکھاتا ہے
- **"کیا میرے ٹولز درست طور پر رجسٹر ہوئے ہیں?"** - Inspector تمام دستیاب ٹولز کی فہرست دکھاتا ہے
- **"جواب کی شکل کیا ہے?"** - Inspector مکمل JSON جوابات دکھاتا ہے
- **"یہ ٹول کام کیوں نہیں کر رہا?"** - Inspector تفصیلی خرابی کے پیغامات دکھاتا ہے

## پیشگی تقاضے

- Node.js 26.14.0 LTS (کمانڈ لائن کی جانچ کے لیے استعمال ہوا)
- npm (Node.js کے ساتھ شامل ہوتا ہے)
- جانچنے کے لیے ایک MCP سرور (دیکھیں [ماڈیول 3.1 - پہلا سرور](../01-first-server/README.md))

## انسٹالیشن

Inspector 2.17.0 ایک [اپ اسٹریم سیکیورٹی ایڈوائزری](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
سے متاثر ہے۔ اس کے بجائے درست شدہ 2.18.0 ریلیز استعمال کریں۔

ان کمانڈز کے لیے ضروری ہے کہ Inspector 2.18.0 آپ کی npm رجسٹری میں دستیاب ہو۔
اگر رجسٹری کو یہ ورژن نہ ملے تو
[سورس سے بلڈ کرنے کی ہدایات](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
استعمال کرکے CLI تک محدود متبادل اختیار کریں؛ اس کے بجائے پرانا ورژن استعمال نہ کریں۔

### آپشن 1: npx کے ساتھ چلائیں (فوری جانچ کے لیے تجویز کردہ)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### آپشن 2: عالمی طور پر انسٹال کریں

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### آپشن 3: اپنے پروجیکٹ میں شامل کریں

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

شامل کریں `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## اپنے سرور سے کنکشن

پروٹوکول کا دور منتخب کریں **جدید** UI میں۔ CLI کمانڈز میں لازماً
`--protocol-era modern`شامل کریں؛ عارضی ہدف کے لیے طے شدہ ترتیب legacy ہو سکتی ہے۔
اوپر دیا گیا سورس سے بلڈ کرنے کا متبادل CLI کا احاطہ کرتا ہے، ویب UI کا نہیں۔

ایک مکمل مقامی مثال کے لیے،
[TypeScript کے پہلے سرور کی گائیڈ](../01-first-server/solution/typescript/README.md):
پر عمل کریں، اسے انسٹال اور بلڈ کریں، پھر اس کی Inspector CLI کمانڈ استعمال کرکے `add`
ٹول کی فہرست دیکھیں۔ ذیل کی کمانڈز میں سرور کے راستے بطور نمونہ دیے گئے ہیں؛ انہیں اپنے
سرور کے راستوں سے بدلیں۔

### stdio سرورز (مقامی عمل)

ان سرورز کے لیے جو معیاری اِن پٹ/اور آؤٹ پٹ کے ذریعے رابطہ کرتے ہیں:

Inspector سرور کو کم سے کم ماحول کے ساتھ شروع کرتا ہے، اس لیے شیل کے متغیرات
خودکار طور پر آگے نہیں بھیجے جاتے۔ صرف غیر حساس قدروں کے لیے `-e` استعمال کریں۔
ایسے سرورز کے لیے جنہیں اسناد درکار ہوں،
آرگومنٹس میں راز رکھنے کے بجائے اپنے ماحول کے لیے موزوں محفوظ اسناد کا طریقۂ کار استعمال کریں۔

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

کمانڈ کے آرگومنٹس عمل کی فہرستوں اور شیل کی ہسٹری میں دکھائی دے سکتے ہیں۔
حقیقی اسناد کمانڈ لائن پر نہ رکھیں۔

### Streamable HTTP سرورز (نیٹ ورک)

HTTP سروسز کے طور پر چلنے والے سرورز کے لیے:

1. پہلے اپنا سرور شروع کریں:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector لانچ کریں اور کنیکٹ کریں:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector انٹرفیس کا جائزہ

درج ذیل تصوری خاکہ Inspector کے ایک سیشن کی وضاحت کرتا ہے؛ یہ موجودہ UI کا
بالکل درست اسکرین شاٹ نہیں ہے:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## ٹولز کی جانچ

### دستیاب ٹولز کی فہرست

اِن پٹ اسکیمہ اُن پیرامیٹرز کی وضاحت کرتا ہے جنہیں ایک ٹول قبول کرتا ہے۔

1. پر کلک کریں **Tools** ٹیب
2. Inspector خودکار طور پر کال کرتا ہے `tools/list`
3. آپ کو تمام رجسٹر شدہ ٹولز یہ معلومات سمیت نظر آئیں گے:
   - ٹول کا نام
   - تفصیل
   - اِن پٹ اسکیمہ (پیرامیٹرز)

### ٹول چلانا

1. فہرست سے ایک ٹول منتخب کریں
2. فارم میں مطلوبہ پیرامیٹرز بھریں
3. پر کلک کریں **Run Tool**
4. نتائج کے پینل میں جواب دیکھیں

**مثال: کیلکولیٹر ٹول کی جانچ**

یہ نتیجہ محض وضاحتی مثال ہے؛ درست متن سرور کے لحاظ سے مختلف ہوگا۔

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### ٹول کی خرابیوں کو ڈیبگ کرنا

ٹول ناکام ہونے پر Inspector یہ دکھاتا ہے:

درج ذیل پروٹوکول کی خرابی محض وضاحتی مثال ہے۔ بعض ٹول کی خرابیاں اس کے بجائے
ایک ٹول نتیجہ لوٹاتی ہیں جس میں `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

عام خرابی کے کوڈ:
| کوڈ | مطلب |
|------|---------|
| -32700 | پارس کی خرابی (غلط JSON) |
| -32600 | غلط درخواست |
| -32601 | طریقہ نہیں ملا |
| -32602 | غلط پیرامیٹرز |
| -32603 | اندرونی خرابی |

---

## وسائل کی جانچ

### وسائل کی فہرست

URI کسی وسیلے کی شناخت کرتا ہے؛ اس کی MIME قسم اس مواد کی نوعیت بیان کرتی ہے جو یہ
لوٹاتا ہے، مثلاً `application/json`.

1. پر کلک کریں **Resources** ٹیب
2. Inspector کال کرتا ہے `resources/list`
3. آپ کو یہ نظر آئے گا:
   - وسائل کے URI
   - نام اور تفصیلات
   - MIME اقسام

### وسیلا پڑھنا

1. ایک وسیلا منتخب کریں
2. پر کلک کریں **Read Resource**
3. لوٹایا گیا مواد دیکھیں

**وضاحتی آؤٹ پٹ:** آپ کے سرور کا وسیلا اور مواد مختلف ہوگا۔

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## پرامپٹس کی جانچ

### پرامپٹس کی فہرست

1. پر کلک کریں **Prompts** ٹیب
2. Inspector کال کرتا ہے `prompts/list`
3. دستیاب پرامپٹ ٹیمپلیٹس دیکھیں

### پرامپٹ حاصل کرنا

1. ایک پرامپٹ منتخب کریں
2. درکار آرگومنٹس بھریں
3. پر کلک کریں **Get Prompt**
4. رینڈر کیے گئے پرامپٹ پیغامات دیکھیں

---

## پیغام لاگ کا تجزیہ

پیغام لاگ میں MCP پروٹوکول کے پیغامات دکھائی دیتے ہیں۔ `2026-07-28` میں نہیں ہوتا
`initialize` ہینڈشیک، اور اس سے پہلے کوئی درخواست بھیجنا ضروری نہیں۔ ہر سرور کے لیے لازم ہے کہ وہ
نافذ کرے `server/discover`؛ کلائنٹ اسے کال کر سکتا ہے، یا ایک عام
درخواست پہلے بھیج سکتا ہے، کیونکہ ہر درخواست میں اپنا ورژن اور صلاحیتیں شامل ہوتی ہیں
میں `_meta`.

ذیل کے دونوں ٹرانسکرپٹس **دو درست ترتیبوں کی مثالیں ہیں**, کوئی اصول نہیں
جس کی پیروی Inspector یا کوئی اور کلائنٹ کرتا ہو۔ انہیں مختصر کیا گیا ہے: پڑھنے میں آسانی کے لیے لازمی
درخواست کا میٹاڈیٹا اور مواد شامل نہیں۔ خام درخواستوں کے لیے مکمل
[دستی HTTP مثال](../08-testing/README.md#manual-testing) استعمال کریں۔

**مثال A: یہ کلائنٹ پہلے دریافت کرتا ہے.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**مثال B: یہ کلائنٹ دریافت کا مرحلہ چھوڑ دیتا ہے.** `tools/list` پہلی جدید
درخواست ہے، اور یہ کامیاب ہوتی ہے:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

مشترک `first-request-without-discovery` مرحلے کی
[3.17 وائر ٹرانسکرپٹ](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) جانچ کرتی ہے
مثال B کو حقیقی سرور کے ساتھ۔ اسے چلائیں
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### کن باتوں پر نظر رکھیں

- **درخواست/جواب کے جوڑے**: ہر `→` کا ایک مماثل جواب ہونا چاہیے `←`
- **خرابی کے پیغامات**: تلاش کریں `"error"` جوابات میں
- **وقت بندی**: بہت زیادہ وقفے کارکردگی کے مسائل کی نشاندہی کر سکتے ہیں
- **پروٹوکول ورژن**: ہر درخواست کا `_meta` سرور کے `supportedVersions`میں سے ایک ورژن ظاہر کرتا ہے؛ غیر معاون ورژن خرابی لوٹاتا ہے `-32022`

---

## VS Code انضمام

آپ Inspector براہِ راست VS Code سے چلا سکتے ہیں:

### launch.json استعمال کرنا

تعمیر شدہ [TypeScript کے پہلے سرور کا نمونہ](../01-first-server/solution/typescript/README.md)
VS Code ورک اسپیس کے طور پر کھولیں۔ درج ذیل کنفیگریشنز اس کا
`build/index.js`استعمال کرتی ہیں؛ پہلے نمونہ بلڈ کریں۔

سب سے پہلے ایک نیا بے ترتیب `MCP_INSPECTOR_API_TOKEN` ماحولیاتی متغیر میں بنائیں
جو VS Code شروع کرنے کے لیے استعمال ہوگا۔ مثال کے طور پر، Node.js دستیاب ہونے والے شیل میں:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

اسی ماحول سے VS Code شروع کریں تاکہ اس کے ٹاسکس اور لانچ کنفیگریشن
اسی قدر کو استعمال کریں۔ ٹوکن کسی کے ساتھ شیئر نہ کریں۔

شامل کریں `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Tasks استعمال کرنا

شامل کریں `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

ٹاسک اور براؤزر ایک ہی ماحولیاتی ٹوکن استعمال کرتے ہیں۔ ٹاسک
Inspector کی اپنی براؤزر ونڈو بند کرتا ہے؛ اس کا `endsPattern` ویب
سروس کے تیار ہونے کے پیغام کا انتظار کرتا ہے۔ ٹوکن اور مقامی URL نجی رکھیں۔

---

## ڈیبگنگ کے عام منظرنامے

### منظرنامہ 1: سرور کنیکٹ نہیں ہوتا

**علامات:** Inspector میں "منقطع" دکھائی دیتا ہے یا "کنیکٹ ہو رہا ہے..." پر اٹک جاتا ہے

**چیک لسٹ:**
1. ✅ کیا سرور کی کمانڈ درست ہے؟
2. ✅ کیا تمام انحصارات انسٹال ہیں؟
3. ✅ کیا سرور کا راستہ مطلق ہے یا موجودہ ڈائریکٹری کے لحاظ سے ہے؟
4. ✅ کیا مطلوبہ ماحولیاتی متغیرات سیٹ ہیں؟

**ڈیبگنگ کے اقدامات:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### منظرنامہ 2: ٹولز ظاہر نہیں ہوتے

**علامات:** Tools ٹیب میں فہرست خالی دکھائی دیتی ہے

**ممکنہ وجوہات:**
1. سرور کی ابتدا کے دوران ٹولز رجسٹر نہیں ہوئے
2. سرور شروع ہونے کے بعد کریش ہوگیا
3. `tools/list` ہینڈلر خالی ارے لوٹا رہا ہے

**ڈیبگنگ کے اقدامات:**
1. پیغام لاگ میں یہ تلاش کریں `tools/list` جواب
2. اپنے ٹول رجسٹریشن کوڈ میں لاگنگ شامل کریں
3. تصدیق کریں کہ `@mcp.tool()` ڈیکوریٹرز موجود ہیں (Python)

### منظرنامہ 3: ٹول خرابی لوٹاتا ہے

**علامات:** ٹول کال خرابی کا جواب لوٹاتی ہے

**ڈیبگنگ کا طریقہ:**
1. خرابی کا پیغام غور سے پڑھیں
2. جانچیں کہ پیرامیٹر کی اقسام اسکیمے سے مطابقت رکھتی ہیں
3. try/catch شامل کریں جس میں خرابی کے تفصیلی پیغامات ہوں
4. اسٹیک ٹریسز کے لیے سرور لاگز دیکھیں

**بہتر خرابی ہینڈلنگ کی مثال:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### منظرنامہ 4: وسیلے کا مواد خالی ہے

**علامات:** وسیلہ تو لوٹتا ہے لیکن مواد خالی یا null ہوتا ہے

**چیک لسٹ:**
1. ✅ فائل کا راستہ یا URI درست ہے
2. ✅ سرور کو وسیلہ پڑھنے کی اجازت ہے
3. ✅ وسیلے کا مواد درست طور پر لوٹایا جا رہا ہے

---

## Inspector کی جدید خصوصیات

### حسبِ منشا ہیڈرز (HTTP اور SSE)

یہ کمانڈز ایک نمونہ ٹوکن استعمال کرتی ہیں۔ حقیقی اسناد کمانڈ لائن پر دینے سے گریز کریں،
کیونکہ دوسرے عمل یا شیل کی ہسٹری انہیں ظاہر کر سکتی ہے۔

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector کی خرابیوں کے لیے اسٹیک ٹریسز

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (یا `DEBUG`) ناکامی پر Inspector کو مکمل اسٹیک ٹریسز دکھانے پر مجبور کرتا ہے۔ یہ جاننے کے لیے کہ آپ کا سرور کیا کر رہا ہے، اس کا stderr آؤٹ پٹ دیکھیں، جسے Inspector ویب UI میں دکھاتا ہے، اور ہسٹری پینل میں موجود پیغامات بھی دیکھیں۔

### سیشنز کی ریکارڈنگ

Inspector بعد کے تجزیے کے لیے پیغام لاگز ایکسپورٹ کر سکتا ہے:
1. کلک کریں **Export Log** پیغام پینل میں
2. JSON فائل محفوظ کریں
3. شیئر کرنے سے پہلے اس لاگ سے اسناد، ٹوکنز، ذاتی ڈیٹا اور دیگر
   حساس معلومات ہٹا دیں۔

---

## بہترین طریقۂ کار

1. **جلد اور بار بار جانچیں** - Inspector کو ڈیولپمنٹ کے دوران استعمال کریں، صرف مسئلہ آنے پر نہیں
2. **سادہ آغاز کریں** - پیچیدہ ٹول کالز سے پہلے بنیادی کنیکٹیویٹی جانچیں
3. **اسکیمہ دیکھیں** - بہت سی خرابیاں پیرامیٹر کی اقسام کے عدم تطابق سے پیدا ہوتی ہیں
4. **خرابی کے پیغامات پڑھیں** - MCP کی خرابیاں عموماً وضاحتی ہوتی ہیں
5. **Inspector کھلا رکھیں** - اس سے ڈیولپمنٹ کے دوران مسائل کی بروقت نشاندہی ہوتی ہے

---

## خلاصہ

Inspector سرور کی خصوصیات دریافت کرنے، انہیں کال کرنے اور
جوابات کی جانچ کرنے میں مدد دیتا ہے۔ اس سبق کی مثالوں کے لیے جدید پروٹوکول موڈ استعمال کریں۔

## اپنی سمجھ جانچیں

1. ٹولز کی فہرست دکھانے پر Inspector کیا دکھاتا ہے؟
2. کیا کسی مقامی ٹول کال کی کامیابی یہ ثابت کرتی ہے کہ ریموٹ ڈیپلائمنٹ محفوظ ہے؟

ٹولز کی فہرست سرور کے دستیاب ٹولز بیان کرتی ہے۔ کامیاب کال سے
رویے کی جانچ میں مدد ملتی ہے، لیکن اس سے ریموٹ ڈیپلائمنٹ کی سیکیورٹی ثابت نہیں ہوتی۔

## اگلا کیا ہے

جاری رکھیں [MCP سیکیورٹی](../../02-Security/README.md)۔ پھر یہ مراحل مکمل کریں:
[سادہ توثیق](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)، اور
[Microsoft Entra سیکیورٹی](../../05-AdvancedTopics/mcp-security-entra/README.md).
اس کے بعد، واپس جائیں [جانچ](../08-testing/README.md) اور
[ڈیپلائمنٹ](../09-deployment/README.md).

---

## اضافی وسائل

- [MCP Inspector GitHub ریپوزٹری](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - پروٹوکول پیغامات](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->