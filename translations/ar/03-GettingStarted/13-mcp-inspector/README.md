# تصحيح الأخطاء باستخدام MCP Inspector

يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ. **الوقت التقديري:** 30–45 دقيقة، دون احتساب الإعداد.
**المتطلب السابق:** [خادمك الأول](../01-first-server/README.md) و
[Streamable HTTP](../06-http-streaming/README.md).

**المسار:** [السابق: Streamable HTTP](../06-http-streaming/README.md) |
[التالي: أمان MCP](../../02-Security/README.md).

> [!NOTE]
> تستخدم أمثلة الشبكة في هذا الدليل **Streamable HTTP** نقل
> (`--transport http`) ونقطة النهاية الخاصة بالخادم `/mcp` نقطة النهاية القديمة لـ HTTP+SSE
> نقل (`/sse` نقطة النهاية) أُهملت في مواصفات MCP `2025-03-26`؛ استخدم
> `--transport sse` لاختبار الخوادم القديمة التي لم تُرحّل بعد فحسب.

يُعدّ **MCP Inspector** أداة أساسية لتصحيح الأخطاء، تتيح لك اختبار خوادم MCP واستكشاف مشكلاتها تفاعليًا دون الحاجة إلى تطبيق مضيف ذكاء اصطناعي متكامل. اعتبرها «Postman لـ MCP»؛ فهي توفر واجهة مرئية لإرسال الطلبات وعرض الاستجابات وفهم سلوك خادمك.

## ما ستتعلّمه

وصّل Inspector بخادم، وافحص أدواته واستجاباته، واستخدم تفاصيل
الأخطاء لاستكشاف مشكلات الطلبات وإصلاحها.

## لماذا تستخدم MCP Inspector؟

عند إنشاء خوادم MCP، ستواجه غالبًا التحديات التالية:

- **"هل يعمل خادمي أصلًا?"** - يعرض Inspector حالة الاتصال
- **"هل سُجّلت أدواتي على النحو الصحيح?"** - يسرد Inspector جميع الأدوات المتاحة
- **"ما تنسيق الاستجابة?"** - يعرض Inspector استجابات JSON كاملة
- **"لماذا لا تعمل هذه الأداة?"** - يعرض Inspector رسائل خطأ مفصّلة

## المتطلبات السابقة

- Node.js 26.14.0 LTS (لإجراء فحوصات سطر الأوامر)
- npm (يأتي مع Node.js)
- خادم MCP للاختبار (اطّلع على [الوحدة 3.1 - الخادم الأول](../01-first-server/README.md))

## التثبيت

يتأثر Inspector 2.17.0 بتنبيه أمني [من جهة المنبع](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
استخدم الإصدار المصحح 2.18.0 بدلًا منه.

تتطلب هذه الأوامر توفر Inspector 2.18.0 في سجل npm لديك.
إذا لم يعثر السجل على هذا الإصدار، فاستخدم
[تعليمات البناء من المصدر](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
كبديل يقتصر على CLI، بدلًا من استخدام إصدار أقدم.

### الخيار 1: التشغيل باستخدام npx (موصى به للاختبار السريع)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### الخيار 2: التثبيت على مستوى النظام

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### الخيار 3: الإضافة إلى مشروعك

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

أضف إلى `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## الاتصال بخادمك

حدّد حقبة البروتوكول **الحديثة** في واجهة المستخدم. يجب أن تتضمن أوامر CLI
`--protocol-era modern`؛ وقد يكون الإعداد الافتراضي لهدف مؤقت هو القديم.
يغطي البديل المبني من المصدر أعلاه CLI، وليس واجهة الويب.

للحصول على مثال محلي متكامل، اتبع
[دليل الخادم الأول لـ TypeScript](../01-first-server/solution/typescript/README.md):
وثبّته وابنه، ثم استخدم أمر Inspector CLI الخاص به لسرد `add`
الأداة. تستخدم الأوامر أدناه مسارات خوادم افتراضية؛ استبدلها بالمسارات
الخاصة بخادمك.

### خوادم stdio (عملية محلية)

للخوادم التي تتواصل عبر الإدخال القياسي/والإخراج:

يشغّل Inspector الخادم ببيئة محدودة، لذا لا تُمرر متغيرات الصَدَفة
تلقائيًا. استخدم `-e` للقيم غير الحساسة فقط.
أما الخوادم التي تتطلب بيانات اعتماد، فاستخدم آلية آمنة لبيانات الاعتماد
تناسب بيئتك، بدلًا من وضع الأسرار في الوسائط.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

قد تظهر وسيطات الأوامر في قوائم العمليات وسجل الصَدَفة. لا تضع
بيانات اعتماد حقيقية في سطر الأوامر.

### خوادم Streamable HTTP (شبكة)

للخوادم التي تعمل كخدمات HTTP:

1. ابدأ تشغيل خادمك أولًا:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. شغّل Inspector واتصل:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## نظرة عامة على واجهة Inspector

يوضح المخطط المفاهيمي التالي جلسة Inspector؛ وهو ليس
لقطة شاشة مطابقة للواجهة الحالية:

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

## اختبار الأدوات

### سرد الأدوات المتاحة

يصف مخطط الإدخال المعلمات التي تقبلها الأداة.

1. انقر على علامة التبويب **الأدوات** (Tools)
2. يستدعي Inspector تلقائيًا `tools/list`
3. ستظهر لك جميع الأدوات المسجّلة مع:
   - اسم الأداة
   - الوصف
   - مخطط الإدخال (المعلمات)

### استدعاء أداة

1. حدّد أداة من القائمة
2. املأ المعلمات المطلوبة في النموذج
3. انقر على **تشغيل الأداة**
4. اعرض الاستجابة في لوحة النتائج

**مثال: اختبار أداة حاسبة**

هذه نتيجة توضيحية؛ ويعتمد النص الدقيق على الخادم.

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

### تصحيح أخطاء الأدوات

عند تعذّر أداة، يعرض Inspector:

ما يلي خطأ بروتوكول توضيحي. أما بعض حالات تعذّر الأدوات فتُرجع بدلًا من ذلك
نتيجة أداة تتضمن `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

رموز الأخطاء الشائعة:
| الرمز | المعنى |
|------|---------|
| -32700 | خطأ في التحليل (JSON غير صالح) |
| -32600 | طلب غير صالح |
| -32601 | الطريقة غير موجودة |
| -32602 | معلمات غير صالحة |
| -32603 | خطأ داخلي |

---

## اختبار الموارد

### سرد الموارد

يحدد URI المورد؛ ويصف نوع MIME نوع المحتوى الذي
يعيده، مثل `application/json`.

1. انقر على علامة التبويب **الموارد** (Resources)
2. يستدعي Inspector `resources/list`
3. ستظهر لك:
   - معرّفات URI للموارد
   - الأسماء والأوصاف
   - أنواع MIME

### قراءة مورد

1. حدّد موردًا
2. انقر على **قراءة المورد**
3. اعرض المحتوى المُعاد

**مخرجات توضيحية:** سيختلف المورد والمحتوى على خادمك.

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

## اختبار المطالبات

### سرد المطالبات

1. انقر على علامة التبويب **المطالبات** (Prompts)
2. يستدعي Inspector `prompts/list`
3. اعرض قوالب المطالبات المتاحة

### الحصول على مطالبة

1. حدّد مطالبة
2. املأ أي وسيطات مطلوبة
3. انقر على **الحصول على المطالبة**
4. اطّلع على رسائل المطالبة المعروضة

---

## تحليل سجل الرسائل

يعرض سجل الرسائل رسائل بروتوكول MCP. `2026-07-28` لا يتضمن
`initialize` مصافحة، وليس من الضروري أن يسبقه أي طلب. يجب على كل خادم أن
ينفّذ `server/discover`؛ ويمكن للعميل استدعاؤه أو إرسال طلب عادي
أولًا، لأن كل طلب يحمل إصدارَه وقدراته الخاصة
في `_meta`.

النصّان التاليان هما **مثالان على ترتيبين صالحين**, وليستا قاعدة
يتبعها Inspector أو أي عميل آخر. وهما مختصران: إذ يحذفان
البيانات الوصفية الإلزامية للطلبات والمحتوى لسهولة القراءة. استخدم مثال HTTP
[اليدوي الكامل](../08-testing/README.md#manual-testing) للطلبات الخام.

**المثال أ: يكتشف هذا العميل أولًا.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**المثال ب: يتخطى هذا العميل الاكتشاف.** `tools/list` هو أول طلب حديث
وينجح:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

تتحقق `first-request-without-discovery` خطوة
[في سجل الأسلاك 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) من
المثال ب مقابل خادم حقيقي. شغّله مع
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### ما ينبغي الانتباه إليه

- **الطلب/أزواج الاستجابات**: ينبغي أن يقابل كل `→` استجابة مطابقة `←`
- **رسائل الخطأ**: ابحث عن `"error"` في الاستجابات
- **التوقيت**: قد تشير الفجوات الكبيرة إلى مشكلات في الأداء
- **إصدار البروتوكول**: يعلن حقل `_meta` كل طلب عن إصدار من إصدارات الخادم `supportedVersions`؛ ويؤدي الإصدار غير المدعوم إلى خطأ `-32022`

---

## التكامل مع VS Code

يمكنك تشغيل Inspector مباشرةً من VS Code:

### استخدام launch.json

افتح نموذج [الخادم الأول لـ TypeScript المُنشأ](../01-first-server/solution/typescript/README.md)
بوصفه مساحة عمل VS Code. تستخدم الإعدادات التالية ملف
`build/index.js`؛ ابنِ النموذج أولًا.

أولًا، أنشئ رمزًا عشوائيًا جديدًا `MCP_INSPECTOR_API_TOKEN` في البيئة
المستخدمة لتشغيل VS Code. مثلًا، في صدفة يتوفر فيها Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

شغّل VS Code من تلك البيئة لكي ترث مهامه وإعدادات التشغيل
القيمة نفسها. لا تشارك الرمز.

أضف إلى `.vscode/launch.json`:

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

### استخدام المهام

أضف إلى `.vscode/tasks.json`:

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

تستخدم المهمة والمتصفح الرمز نفسه المُمرر عبر البيئة. وتوقف المهمة
نافذة المتصفح الخاصة بـ Inspector؛ بينما تنتظر خاصية `endsPattern` جاهزية خدمة الويب
رسالة الجاهزية. أبقِ الرمز وعنوان URL المحلي خاصين.

---

## سيناريوهات شائعة لتصحيح الأخطاء

### السيناريو 1: تعذّر اتصال الخادم

**الأعراض:** يعرض Inspector «غير متصل» أو يظل عالقًا عند «جارٍ الاتصال...»

**قائمة التحقق:**
1. ✅ هل أمر الخادم صحيح؟
2. ✅ هل ثُبّتت جميع التبعيات؟
3. ✅ هل مسار الخادم مطلق أم نسبي إلى الدليل الحالي؟
4. ✅ هل ضُبطت متغيرات البيئة المطلوبة؟

**خطوات تصحيح الأخطاء:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### السيناريو 2: لا تظهر الأدوات

**الأعراض:** تعرض علامة تبويب الأدوات قائمة فارغة

**الأسباب المحتملة:**
1. لم تُسجّل الأدوات أثناء تهيئة الخادم
2. تعطّل الخادم بعد بدء التشغيل
3. `tools/list` معالج يعيد مصفوفة فارغة

**خطوات تصحيح الأخطاء:**
1. تحقق من سجل الرسائل بحثًا عن استجابة `tools/list` الاستجابة
2. أضف تسجيلًا إلى تعليمات تسجيل الأدوات
3. تحقق من وجود `@mcp.tool()` المُزيّنات (Python)

### السيناريو 3: تُرجع الأداة خطأً

**الأعراض:** يعيد استدعاء الأداة استجابة خطأ

**نهج تصحيح الأخطاء:**
1. اقرأ رسالة الخطأ بعناية
2. تحقق من تطابق أنواع المعلمات مع المخطط
3. أضف كتلة try/وcatch تتضمن رسائل خطأ مفصّلة
4. تحقق من سجلات الخادم بحثًا عن تتبعات المكدس

**مثال على تحسين معالجة الأخطاء:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### السيناريو 4: محتوى المورد فارغ

**الأعراض:** يُعاد المورد لكن محتواه فارغ أو null

**قائمة التحقق:**
1. ✅ مسار الملف أو URI صحيح
2. ✅ لدى الخادم إذن بقراءة المورد
3. ✅ يُعاد محتوى المورد على النحو الصحيح

---

## ميزات Inspector المتقدمة

### ترويسات مخصصة (HTTP وSSE)

تستخدم هذه الأوامر رمزًا افتراضيًا. تجنّب تمرير بيانات اعتماد حقيقية في
سطر الأوامر، إذ قد تكشفها عمليات أخرى أو سجل الصَدَفة.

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

### تتبعات المكدس لأخطاء Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (أو `DEBUG`) يجعل Inspector يطبع تتبعات مكدس كاملة عند حدوث عطل. لمعرفة ما يفعله خادمك، انظر إلى مخرجات stderr الخاصة به، التي يعرضها Inspector في واجهة الويب، وإلى الرسائل في لوحة السجل.

### تسجيل الجلسات

يمكن لـ Inspector تصدير سجلات الرسائل لتحليلها لاحقًا:
1. انقر على **تصدير السجل** في لوحة الرسائل
2. احفظ ملف JSON
3. قبل المشاركة، أزل بيانات الاعتماد والرموز والبيانات الشخصية وغيرها من
   المعلومات الحساسة من السجل.

---

## أفضل الممارسات

1. **اختبر مبكرًا وباستمرار** - استخدم Inspector أثناء التطوير، لا عند حدوث الأعطال فحسب
2. **ابدأ ببساطة** - اختبر الاتصال الأساسي قبل استدعاءات الأدوات المعقدة
3. **تحقق من المخطط** - تنشأ أخطاء كثيرة عن عدم تطابق أنواع المعلمات
4. **اقرأ رسائل الخطأ** - تكون أخطاء MCP وصفية عادةً
5. **أبقِ Inspector مفتوحًا** - فهو يساعد على اكتشاف المشكلات أثناء التطوير

---

## الملخص

يساعدك Inspector على اكتشاف ميزات الخادم واستدعائها والتحقق من
الاستجابات. استخدم وضع البروتوكول الحديث في أمثلة هذا الدرس.

## تحقق من فهمك

1. ماذا يعرض Inspector عند سرد الأدوات؟
2. هل يثبت نجاح استدعاء أداة محلية أن النشر عن بُعد آمن؟

تصف قائمة الأدوات الأدوات المتاحة على الخادم. ويساعد نجاح استدعاء
الأداة على التحقق من سلوكها، لكنه لا يثبت أمان النشر عن بُعد.

## ما التالي

تابع إلى [أمان MCP](../../02-Security/README.md). ثم تعرّف على
[المصادقة البسيطة](../11-simple-auth/README.md),
[وOAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)و
[أمان Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
بعد ذلك، عُد إلى [الاختبار](../08-testing/README.md) و
[النشر](../09-deployment/README.md).

---

## موارد إضافية

- [مستودع MCP Inspector على GitHub](https://github.com/modelcontextprotocol/inspector)
- [مواصفات MCP - رسائل البروتوكول](https://modelcontextprotocol.io/specification/2026-07-28/)
- [مواصفات JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->