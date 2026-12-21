# تطبيقات MCP

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** متقدم؛ اختياري. **الوقت التقديري:** 60–120 دقيقة، باستثناء
الإعداد. **المتطلب السابق:** أنشئ واختبر خادمًا في
[مسار التعلّم الأساسي](../README.md#your-learning-path).

**مسار اختياري:** استكشف
[استجلاء MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) أو
العودة إلى [مسار التعلّم](../README.md#your-learning-path).

تتيح MCP Apps للخادم توفير واجهة تفاعلية إلى جانب أداة
ونتيجتها. يمكن لمضيف متوافق عرض تلك الواجهة، بحيث يستطيع المتعلّم العمل
مع النتيجة دون إنشاء واجهة أمامية منفصلة.

## نظرة عامة

يقدّم هذا الدرس امتداد MCP Apps ويوضح كيفية بناء و
تجربة تطبيق بسيط في مضيف متوافق.

## أهداف التعلم

للاطلاع على مثال TypeScript الكامل في `code/typescript/my-app`، شغّل
`npm ci` متبوعًا بـ `npm test` من ذلك الدليل. ينشئ الاختبار واجهة المستخدم
ويستخدم عميلًا رسميًا لـ SDK عبر stdio لاستدعاء كل أداة وقراءة كل
مورد. تستخدم الأمثلة SDK المعياري بالإصدار 2.4.0، وامتداد MCP Apps بالإصدار 2.0.4،
والبروتوكول `2026-07-28`.

بنهاية هذا الدرس، ستكون قادرًا على:

- شرح ماهية تطبيقات MCP.
- متى تستخدم تطبيقات MCP.
- بناء ودمج تطبيقات MCP الخاصة بك.

## تطبيقات MCP - كيف تعمل

تتمثل فكرة MCP Apps في تقديم استجابة تكون في جوهرها مكوّنًا لعرضه. ويمكن أن يتضمن هذا المكوّن عناصر مرئية وتفاعلية، مثل النقر على الأزرار وإدخال المستخدم وغير ذلك. لنبدأ بالجانب الخاص بالخادم وخادم MCP لدينا. لإنشاء مكوّن MCP App، تحتاج إلى إنشاء أداة وكذلك مورد التطبيق. ويرتبط هذان الجزآن عبر resourceUri. 
استخدم
[النموذج الكامل](./code/typescript/README.md) لجميع عمليات الاستيراد والموارد
وتسجيلاتها وتعليمات بدء التشغيل.

إليك مثال. دعنا نحاول تصور ما هو متضمن وما هي الأجزاء التي تفعل ماذا:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

هذا الرسم التصويري يوضح هندسة إنشاء مكون ومنطقه.

```mermaid
flowchart LR
  subgraph Backend[الخلفية: خادم MCP]
    T["تسجيل الأدوات: registerAppTool()"]
    C["تسجيل مورد المكون: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[صفحة الويب الأم]
    H[تطبيق المضيف]
    IFRAME[حاوية IFrame]
    H -->|حقن واجهة تطبيق MCP| IFRAME
  end

  subgraph Frontend[الواجهة الأمامية: تطبيق MCP داخل IFrame]
    UI["واجهة المستخدم: mcp-app.html"]
    EH["معالجات الأحداث: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|النقر يطلق استدعاء أداة الخادم| T
  T -->|بيانات نتيجة الأداة| EH
  EH -->|إرسال رسالة إلى الصفحة الأم| H
```

دعنا نحاول بعد ذلك وصف المسؤوليات لكل من الخلفية والواجهة الأمامية على التوالي.

### الخلفية

هناك أمران نحتاج إلى تحقيقهما هنا:

- تسجيل الأدوات التي نريد التفاعل معها.
- تعريف المكون.

**تسجيل الأداة**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

الكود السابق يصف السلوك، حيث يكشف عن أداة تسمى `get-time`. لا تأخذ مدخلات لكنها في النهاية تنتج الوقت الحالي. لدينا القدرة على تعريف `inputSchema` للأدوات التي تحتاج إلى قبول إدخال من المستخدم.

**تسجيل المكون**

في نفس الملف، نحتاج أيضًا إلى تسجيل المكون:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// سجّل المورد، والذي يعيد ملفات HTML/JavaScript المجمعة لواجهة المستخدم.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

لاحظ كيف نذكر `resourceUri` لربط المكون بأدواته. من المثير للاهتمام أيضًا رد الاتصال حيث نقوم بتحميل ملف الواجهة وإرجاع المكون.

### واجهة المكون الأمامية

تمامًا مثل الخلفية، هناك جزآن هنا:

- واجهة أمامية مكتوبة بلغة HTML خام.
- كود يتعامل مع الأحداث وما يجب القيام به، مثل استدعاء الأدوات أو إرسال رسائل إلى النافذة الأصل.

**واجهة المستخدم**

لنلق نظرة على واجهة المستخدم.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**ربط الأحداث**

الجزء الأخير هو ربط الأحداث. هذا يعني تحديد أي جزء من واجهة المستخدم يحتاج إلى معالجات أحداث وماذا نفعل إذا تم إثارة الأحداث:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// احصل على مراجع العناصر
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// أنشئ مثيل التطبيق
const app = new App({ name: "Get Time App", version: "1.0.0" });

// تعامل مع نتائج الأدوات من الخادم. ضع قبل `app.connect()` لتجنب
// فقدان نتيجة الأداة الأولية.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// اربط زر النقر
getTimeBtn.addEventListener("click", async () => {
  // تتيح `app.callServerTool()` للواجهة طلب بيانات جديدة من الخادم
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// الاتصال بالمضيف
app.connect();
```

كما ترى من الأعلى، هذا كود عادي لربط عناصر DOM بالأحداث. من الجدير بالذكر استدعاء `callServerTool` الذي يستدعي أداة في الخلفية.

## المضيفون الداعمون لتطبيقات MCP وغير الداعمين لها

إن MCP Apps امتداد اختياري ومستقر يُسمى `io.modelcontextprotocol/ui`.
يعلن المضيف الذي يدعمه عن هذا الامتداد في
`io.modelcontextprotocol/clientCapabilities` في كل طلب. وتذكر
[نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ضرورة التعامل مع الامتداد غير المذكور على أنه غير مدعوم، وأن الخادم الذي يقدم
أدوات محسّنة بواجهة المستخدم ينبغي أن يظل يعيد محتوى نصيًا ذا معنى للعملاء الذين
لا يدعمون امتداد واجهة المستخدم.

| الخطوة | المضيف الذي يعلن عن `io.modelcontextprotocol/ui` | المضيف الذي لا يتضمن الامتداد |
| --- | --- | --- |
| عرض الأدوات | يقرأ `_meta.ui.resourceUri` وقد يحمّل مسبقًا `ui://` المورد. | يرى أداة عادية ولا يستفيد من البيانات الوصفية لواجهة المستخدم. |
| استدعاء أداة | يعرض مورد واجهة المستخدم، عادةً في إطار iframe معزول يطبّق `_meta.ui.csp`، ويمرّر النتيجة إليه. | لا يعرض سوى ناتج الأداة `content`، مثل السلسلة الزمنية من `get-time`. |
| إجراءات المتابعة | يستدعي التطبيق `callServerTool()` عبر المضيف. | يستدعي النموذج أو المستخدم الأدوات مباشرةً. |
| ما يمكن للخادم افتراضه | فقط أن الامتداد قد أُعلن عنه. لا يزال بإمكان المضيف أن يقرر عدم العرض. | لا شيء بخصوص العرض. يجب أن تكون نتيجة النص مفهومة بحد ذاتها. |

تعيد كل أداة في نموذج هذا الدرس نتيجةً نصية، لذا تظل تعمل في
مضيف لا يستطيع عرض الواجهة. ويستخدم
[اختبار الخادم](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) عميل SDK عاديًا
لا يعلن عن امتداد واجهة المستخدم، ويستدعي كل أداة ويتحقق من النص
في كل نتيجة. ومن الممارسات الجيدة ألا تضع المعلومات في الواجهة وحدها، وألا
تعتبر دعم البروتوكول `2026-07-28` دعمًا لـ MCP Apps؛ بل تحقّق من
الامتداد المُعلَن عنه بدلًا من ذلك.

## التعامل مع إدخال المستخدم

حتى الآن، رأينا مكونًا يحتوي على زر عند النقر عليه يستدعي أداة. لنر إذا يمكننا إضافة المزيد من عناصر واجهة المستخدم مثل حقل إدخال ونرى إذا يمكننا إرسال معطيات إلى أداة. دعنا ننفذ وظيفة الأسئلة المتكررة (FAQ). إليك كيف يجب أن تعمل:

- يجب أن يكون هناك زر وعنصر إدخال يكتب فيه المستخدم كلمة مفتاحية للبحث مثلًا "الشحن". يجب أن يستدعي هذا أداة في الخلفية تقوم بالبحث في بيانات الأسئلة المتكررة.
- أداة تدعم بحث الأسئلة المتكررة المذكور.

لنضف الدعم اللازم للخلفية أولاً:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

ما نراه هنا هو كيفية تعبئة `inputSchema` وإعطاؤه مخطط `zod` هكذا:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

في المخطط أعلاه نعلن أن لدينا معامل إدخال يسمى `query` وأنه اختياري مع قيمة افتراضية "shipping".

حسنًا، لننتقل إلى *mcp-app.html* لنرى واجهة المستخدم التي نحتاج إلى إنشائها لذلك:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

تُحدِّد التسمية الظاهرة حقل الإدخال. بعد ذلك، اربط الأحداث في
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

في الكود أعلاه قمنا بـ:

- إنشاء مراجع لعناصر واجهة المستخدم التفاعلية.
- التعامل مع نقرة الزر لتحليل قيمة عنصر الإدخال واستدعاء `app.callServerTool()` مع `name` و `arguments` حيث يرسل الأخير `query` كقيمة.

ما يحدث فعليًا عند استدعاء `callServerTool` هو أنه يرسل رسالة إلى النافذة الأصل وهذه النافذة تنتهي باستدعاء خادم MCP.

### جربه

عند تجربة ذلك، ينبغي أن نرى الآن ما يلي:
توضّح هذه الصور المثال؛ وقد تختلف واجهات المضيف.

![حقل استعلام الأسئلة الشائعة مع استجابة قيد التحميل وزر «الحصول على إجابة الأسئلة الشائعة»](../../../../translated_images/ar/faq.f78abe6b2cc68c83.webp)

وهنا حيث نجربه بإدخال مثل "warranty"

![استعلام عن الضمان يُظهر استجابة ضمان لمدة عام ووقت الخادم](../../../../translated_images/ar/faq-input.3e276f1c3d7e061e.webp)

لتشغيل هذا الكود، توجه إلى [قسم الكود](./code/README.md)

## الاختبار في Visual Studio Code

مع تشغيل الخادم النموذجي، حدّد **Copilot** كجلسة VS Code
المستهدفة. شغّل **MCP: Add Server**, اختر **HTTP**, وأدخل
`http://127.0.0.1:3001/mcp`. سمِّ الخادم، ثم اختر **Global** >
**Copilot Global**. راجع أي مطالبات بالثقة قبل قبولها. اطّلع على
[مرجع الإعدادات](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
لوجهات الإعداد الأخرى.

اطلب من المضيف استخدام `get-faq` وفحص تفاصيل استدعاء الأداة. وقد يختلف اختيار النموذج
وواجهة المضيف:

![يطلب VS Code الإذن لتشغيل أداة الأسئلة الشائعة للبحث.](../../../../translated_images/ar/vscode-run.16cbab9436499f32.webp)

على سبيل المثال، قد يعرض المضيف واجهة الأسئلة الشائعة:

![واجهة الأسئلة الشائعة في VS Code تعرض إجابة حول الضمان.](../../../../translated_images/ar/vscode-ui.f2771dcfce25ca0f.webp)

## الواجب

أنشئ لعبة حجر ورقة مقص. يجب أن تتألف من:

واجهة المستخدم:

- قائمة منسدلة بها خيارات
- زر لإرسال الاختيار
- تسمية تعرض من اختار ماذا ومن فاز

الخادم:

- يجب أن يحتوي على أداة حجر ورقة مقص تأخذ "choice" كمدخل. يجب أيضًا أن تعرض اختيار الكمبيوتر وتحدد الفائز

## الحل

[الحل](./assignment/README.md)

## الملخص

تتيح MCP Apps للخادم تقديم واجهة إلى جانب بياناته. ويمكن للمضيف أن
يعرض الواجهة داخل إطار iframe وينقل رسائلها إلى الخادم.
تساعد مكتبات JavaScript وReact على إدارة هذا الاتصال.

## النقاط الرئيسية التي تم تعلمها

إليك ما تعلمته:

- MCP Apps معيار جديد قد يكون مفيدًا عندما تريد تقديم كلٍّ من البيانات وميزات واجهة المستخدم.
- يمكن للمضيفين عزل واجهات التطبيقات داخل إطار iframe. والعزل وحده لا
  يُغني عن مراجعة التطبيق وأذوناته وضوابط الأمان لدى المضيف.

## تحقّق من مدى فهمك

هل إن وضع تطبيق داخل iframe بحد ذاته يجعله جديرًا بالثقة؟ لا. راجع
التطبيق والأذونات ومعالجة الرسائل وضوابط أمان المضيف أيضًا.

## ما التالي

العودة إلى [مسار التعلّم](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->