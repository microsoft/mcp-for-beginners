# إعداد عملاء مضيف MCP الشائعين

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ؛ اختياري. **الوقت التقديري:** 45–90 دقيقة، باستثناء
الإعداد. **المتطلبات الأساسية:** [خادمك الأول](../01-first-server/README.md).

**المسار الاختياري:** من [خادمك الأول](../01-first-server/README.md);
ثم عُد إلى [مسار التعلم](../README.md#your-learning-path).

> [!NOTE]
> تستخدم أمثلة HTTP في هذا الدليل بروتوكول **Streamable HTTP** ويُقدَّم على
> عنوان `/mcp` نقطة النهاية (على سبيل المثال `http://localhost:8080/mcp`). أما
> بروتوكول HTTP+SSE الأقدم (`/sse` فنقطة النهاية) أُهمل في مواصفة MCP
> `2025-03-26`؛ لا تستخدمه إلا مع الخوادم القديمة التي لم تنتقل بعد إلى البروتوكول الأحدث.
> الأمثلة `localhost` محلية فقط. تحتاج الخوادم البعيدة إلى HTTPS وإلى
> مصادقة وتفويض مناسبين.

يشرح هذا الدليل كيفية إعداد خوادم MCP واستخدامها مع تطبيقات مضيفي الذكاء الاصطناعي الشائعة
لكل مضيف أسلوبه الخاص في الإعداد. راجع وثائقه للتأكد من دعمه لإصدار البروتوكول والميزات
الخاصة بالخادم.

## ما ستتعلمه

تحديد المضيف وعملاء MCP لديه، واختيار اتصال محلي أو عبر HTTP،
ومراجعة الأذونات التي يحتاج إليها الخادم قبل الاتصال.

## ما مضيف MCP؟

إن **مضيف MCP** هو تطبيق ذكاء اصطناعي ينشئ عميل MCP لكل
خادم يتصل به. المضيف هو الواجهة التي تستخدمها؛ ويتبادل العملاء
الرسائل مع الخوادم التي توفر الأدوات والبيانات.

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

## المتطلبات الأساسية

- خادم MCP للاتصال به (راجع [الوحدة 3.1 - الخادم الأول](../01-first-server/README.md))
- تطبيق المضيف مثبّت على نظامك
- إلمام أساسي بملفات إعداد JSON

---

## 1. Claude Desktop

**Claude Desktop** هو تطبيق Anthropic الرسمي لسطح المكتب، ويدعم MCP دعمًا أصليًا.

### تثبيت Claude Desktop

1. نزّل Claude Desktop من [claude.ai/download](https://claude.ai/download)
2. ثبّت التطبيق وسجّل الدخول باستخدام حساب Anthropic الخاص بك

### إعداد Claude Desktop

يستخدم Claude Desktop ملف إعداد JSON لتعريف خوادم MCP.
المسارات وأسماء الخوادم الواردة في الأمثلة أدناه مجرد عناصر نائبة؛ استبدلها
بالأوامر الخاصة بالخوادم التي ثبّتها. راجع كل أمر قبل تشغيله.

**موقع ملف الإعداد:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**مثال على الإعداد:**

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

### خيارات الإعداد

| الحقل | الوصف | مثال |
|-------|-------------|---------|
| `command` | الملف التنفيذي الذي سيتم تشغيله | `"python"`, `"node"`, `"npx"` |
| `args` | وسيطات سطر الأوامر | `["-m", "my_server"]` |
| `env` | متغيرات البيئة | `{"API_KEY": "xxx"}` |
| `cwd` | دليل العمل | `"/path/to/server"` |

> **الخوادم البعيدة:** `claude_desktop_config.json` يشغّل (stdio)
> الخوادم المحلية. لربط Claude Desktop بخادم Streamable HTTP بعيد، افتح
> **الإعدادات ← الموصلات ← إضافة موصل مخصص** وأدخل
> `https://.../mcp` عنوان URL الخاص بالخادم. راجع [الاتصال بخوادم MCP البعيدة](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### اختبار الإعداد

1. احفظ ملف الإعداد
2. أعد تشغيل Claude Desktop بالكامل (أغلقه ثم افتحه مجددًا)
3. افتح محادثة جديدة
4. ابحث عن رمز 🔌 الذي يشير إلى الخوادم المتصلة
5. جرّب أن تطلب من Claude استخدام إحدى أدواتك

### استكشاف أخطاء Claude Desktop وإصلاحها

**الخادم غير ظاهر:**
- تحقق من صياغة ملف الإعداد باستخدام مدقق JSON
- تأكد من صحة مسار الأمر
- تحقق من سجلات Claude Desktop: مساعدة ← إظهار السجلات

**يتعطل الخادم عند بدء التشغيل:**
- اختبر الخادم يدويًا في الطرفية أولًا
- تحقق من ضبط متغيرات البيئة بشكل صحيح
- تأكد من تثبيت جميع التبعيات

---

## 2. VS Code مع GitHub Copilot

يدعم VS Code بروتوكول MCP من خلال إضافات GitHub Copilot Chat.

### متطلبات VS Code الأساسية

1. تثبيت VS Code 1.99 أو إصدار أحدث
2. تثبيت إضافة GitHub Copilot
3. تثبيت إضافة GitHub Copilot Chat

### إعداد VS Code

لبدء جلسة Copilot جديدة، اتبع [درس VS Code](../04-vscode/README.md)
واستخدم إعداد Copilot الأصلي. تستخدم الأمثلة أدناه التنسيق الأقدم الذي يديره
المحرر الخاص ببيئة Local المهملة؛ ويمكن تمرير الإدخالات الحالية المؤهلة
إلى Copilot. راجع [مرجع الإعداد](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
للتعرّف على التنسيقات والقيود المختلفة.

**إعداد مساحة العمل القديمة** (`.vscode/mcp.json`):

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

استخدم `"type": "http"` للخوادم التي تستخدم نقل Streamable HTTP، و `"type": "sse"` للخوادم التي ما زالت تستخدم نقل HTTP+SSE القديم فقط.

**إعداد المستخدم القديم:** تستخدم إدخالات المستخدم التي يديرها المحرر التنسيق نفسه،
`servers` مثلًا:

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

راجع [استخدام خوادم MCP في VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) للاطلاع على جميع الخيارات.

### استخدام MCP في VS Code

1. افتح جلسة دردشة وحدد **Copilot** كهدف للجلسة.
2. حدد **تهيئة الأدوات** في حقل إدخال الدردشة لرؤية أدوات MCP وتمكينها أو تعطيلها
3. استخدم اللغة الطبيعية لاستدعاء الأدوات: «احسب 25 * 48 باستخدام الآلة الحاسبة»

### استكشاف أخطاء VS Code وإصلاحها

**لا يتم تحميل خوادم MCP:**
- تحقق من لوحة الإخراج ← «MCP» للاطلاع على سجلات الأخطاء
- أعد تحميل النافذة: Ctrl+Shift+P ← «Developer: Reload Window»
- تحقق أولًا من أن الخادم يعمل بصورة مستقلة

---

## 3. Cursor

**Cursor** هو محرر شيفرات يركز على الذكاء الاصطناعي ويتضمن دعمًا مدمجًا لـ MCP.

### تثبيت Cursor

1. نزّل Cursor من [cursor.com](https://cursor.com)
2. ثبّت التطبيق وسجّل الدخول

### إعداد Cursor

يستخدم Cursor تنسيق إعداد مشابهًا لـ Claude Desktop.

**موقع ملف الإعداد:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**مثال على الإعداد:**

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

يستخدم الإدخال `github` خادم MCP البعيد الرسمي من GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server))الأقدم `@modelcontextprotocol/server-github` حزمة npm مؤرشفة ولم تعد تخضع للصيانة. `${env:GITHUB_PAT}` يقرأ رمز الوصول الشخصي إلى GitHub من بيئتك، لذا لا يُخزَّن الرمز في الملف.

### استخدام MCP في Cursor

1. افتح دردشة الذكاء الاصطناعي في Cursor (Ctrl+L / Cmd+L)
2. تظهر أدوات MCP تلقائيًا ضمن الاقتراحات
3. اطلب من الذكاء الاصطناعي تنفيذ مهام باستخدام الخوادم المتصلة

---

## 4. Cline

**Cline** هو وكيل برمجة مفتوح المصدر يعمل كإضافة لـ VS Code، أو مكوّن إضافي لـ JetBrains، أو أداة لسطر الأوامر. وتشترك جميعها في دعم MCP نفسه. تستخدم الأقسام أدناه واجهة سطر الأوامر.

### تثبيت Cline

```bash
npm install -g cline
```

### إعداد Cline

سجّل الدخول أو أعد إعداد موفّر نموذج أولًا:

```bash
cline auth
```

أضف خوادم MCP باستخدام المعالج التفاعلي. بالنسبة إلى خادم stdio، كل ما يأتي بعد `--` هو الأمر ووسيطاته؛ أما الخوادم البعيدة فتتطلب نقلًا وعنوان URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

يتطلب المعالج طرفية تفاعلية (TTY).

### استخدام Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

راجع `cline --help` و [cline.bot](https://cline.bot) للاطلاع على جميع الخيارات.

---

## 5. Windsurf

**Windsurf** هو محرر آخر للشيفرات مدعوم بالذكاء الاصطناعي ويتضمن دعمًا لـ MCP.

### إعداد Windsurf

أصبح Windsurf الآن جزءًا من Devin Desktop، وقد تغير إعداد MCP فيه. تُعدّ خوادم MCP في ملف `mcp_config.json` على مستوى المشروع، إما أن يكون (مُدرجًا في مستودع الشيفرة) أو خاصًا بالمستخدم. يوضّح [توثيق MCP](https://docs.windsurf.com/windsurf/cascade/mcp)مواقع الملفات وتنسيقها. وهو يدعم عمليات النقل stdio وStreamable HTTP وSSE.

---

## مقارنة أنواع النقل

تحقق من الوثائق الحالية للمضيف لمعرفة عمليات النقل وإصدارات البروتوكول
المدعومة. يعرّف MCP نوعين قياسيين من عمليات النقل:

- **stdio** (الإدخال القياسي/والإخراج) يربط المضيف بعملية محلية يبدأ تشغيلها.
- **Streamable HTTP** يمكنه الاتصال بخادم محلي أو بعيد (عادةً ما تكون نقطة النهاية
  `/mcp`).

HTTP+SSE القديم (`/sse`) مهمل. ما زالت بعض المضيفات تقبله للخوادم الأقدم،
لكن ينبغي للخوادم الجديدة استخدام Streamable HTTP.

---

## استكشاف الأخطاء الشائعة وإصلاحها

### الخادم لا يبدأ التشغيل

1. **اختبر الخادم يدويًا أولًا:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **تحقق من مسار الأمر:**
   - استخدم المسارات المطلقة متى أمكن
   - تأكد من وجود الملف التنفيذي في PATH

3. **تحقق من التبعيات:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### الخادم متصل لكن الأدوات لا تعمل

1. **تحقق من سجلات الخادم** - تتوفر خيارات لتسجيل السجلات في معظم المضيفات
2. **تحقق من تسجيل الأدوات** - استخدم MCP Inspector للاختبار
3. **تحقق من الأذونات** - تحتاج بعض الأدوات إلى الوصول إلى الملفات/والشبكة

### لم يتم تمرير متغيرات البيئة

- تقوم بعض المضيفات بتنقية متغيرات البيئة
- استخدم حقل `env` الإعداد صراحةً
- تجنب وضع بيانات حساسة في ملفات الإعداد (واستخدم إدارة الأسرار)

---

## أفضل ممارسات الأمان

1. **لا تضع مفاتيح API مطلقًا** في ملفات الإعداد
2. **استخدم متغيرات البيئة** للبيانات الحساسة
3. **قيّد أذونات الخادم** بما يلزم فقط
4. **راجع شيفرة الخادم** قبل منحه إمكانية الوصول إلى نظامك
5. **استخدم قوائم السماح** للوصول إلى نظام الملفات والشبكة

## تحقق من فهمك

لماذا ينبغي مراجعة الخادم قبل إضافته إلى مضيف؟ قد تتمكن أدوات الخادم من الوصول إلى
الملفات أو الشبكات باستخدام الأذونات الممنوحة على جهازك.

## ملخص

يتصل مضيف MCP بكل خادم عبر عميل. اختر وسيلة نقل
يدعمها الطرفان، وراجع أذونات الخادم قبل الاتصال.

---

## ما الخطوة التالية؟

عُد إلى [مسار التعلم](../README.md#your-learning-path). للاطلاع على مواد ذات صلة،
راجع [MCP Inspector](../13-mcp-inspector/README.md),
[خادمك الأول](../01-first-server/README.md)أو
[المواضيع المتقدمة](../../05-AdvancedTopics/README.md).

---

## موارد إضافية

- [وثائق MCP الخاصة بـ Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [استخدام خوادم MCP في VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [مواصفة MCP - عمليات النقل](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [وثائق MCP الخاصة بـ Cursor](https://cursor.com/docs/context/mcp)
- [سجل خوادم MCP الرسمي](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->