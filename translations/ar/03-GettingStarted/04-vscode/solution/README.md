# مثال على إعداد VS Code

يستهدف هذا الدرس [مواصفات MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

إعداد خادم محلي لـ Copilot في VS Code، ثم مقارنة تنسيق الإعدادات القديم الذي يديره
المحرر.

## ما ستتعلمه

إضافة خادم stdio والتحقق من نتيجة استدعاء أداة.

## المتطلبات الأساسية

استخدم VS Code مع Copilot و [خادم TypeScript الأول](../../01-first-server/solution/typescript/README.md)
المضمّن في نسخة كاملة من المستودع.

## إعداد Copilot الحالي

أنشئ [خادم TypeScript الأول](../../01-first-server/solution/typescript/README.md).
في جلسة Copilot، شغّل **MCP: Add Server**, واختر **Command (stdio)**,
وأدخل `node` متبوعًا بالمسار المطلق إلى الملف المبني `build/index.js`.
سمّه `hello-mcp` واختر **Global** > **Copilot Global**. اطلب من Copilot
استخدام أداته `add` وتحقق من نتيجة الأداة. راجع [الدرس](../README.md)
للاطلاع على الخطوات كاملة.

## مثال على الإعدادات القديمة

الإعدادات أدناه مثال أقدم يديره المحرر لـ
Local harness المهمل. يمكن تمرير الإدخالات المؤهلة إلى Copilot، لكن لا يمكن تمرير
موجّه الإدخال الخاص بـ Local في مثال .NET. راجع
[مرجع الإعدادات](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
قبل إعادة استخدامه.

### mcp.json القديم الذي يديره المحرر

إليك ملفًا تستخدمه كمرجع، [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). انسخه إلى `.vscode` مجلد في مساحة العمل التي تفتحها في VS Code.

غيّر إدخال الخادم حسب الحاجة للإشارة إلى خادمك، بما في ذلك الأمر الكامل لتشغيله. استخدم مسارًا مطلقًا أو `${workspaceFolder}`: مسارًا نسبيًا مثل `build/index.js` لا يعمل إلا عندما تكون مساحة العمل التي فتحتها هي مجلد الخادم نفسه.

في ملف المثال المشار إليه أعلاه، يبدو إدخال الخادم كما يلي. يفترض المثال أنك فتحت هذا المستودع بوصفه مساحة العمل، ويبدأ خادم TypeScript من [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)، لذا أنشئ ذلك الخادم أولًا:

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

قد تحتاج إلى إدخال جذر مستودع GitHub، ويمكن الحصول عليه من الأمر، `git rev-parse --show-toplevel`.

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

يتوافق إدخال node.js مع تشغيل `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. ويعمل إدخال .NET أيضًا مع `${workspaceFolder}` بدلًا من `${input:repository-root}` عندما تكون قد فتحت المستودع بوصفه مساحة العمل.

- غيّر إدخال الخادم هذا ليتناسب مع موقع ملف الخادم أو مع ما يلزم لبدء تشغيله، وفقًا لبيئة التشغيل التي اخترتها وموقع الخادم.

## استخدام ميزات الخادم القديم

- انقر على أيقونة `play` بعد أن تضيف *mcp.json* إلى مجلد *.vscode* ،

    لاحظ تغيّر أيقونة الأدوات لزيادة عدد الأدوات المتاحة. تقع أيقونة الأدوات فوق حقل الدردشة مباشرةً في GitHub Copilot.

## تشغيل أداة في الواجهة القديمة

- اكتب في نافذة الدردشة موجّهًا يطابق وصف أداتك. على سبيل المثال، لتشغيل الأداة `add` اكتب شيئًا مثل «أضف 3 إلى 20».

    ينبغي أن تظهر أداة فوق مربع نص الدردشة، لتختار تشغيلها كما في هذا المثال المرئي:

    ![واجهة الدردشة السابقة التي تطلب الموافقة على تشغيل أداة الجمع.](../../../../../translated_images/ar/vscode-agent.d5a0e0b897331060.webp)

    ينبغي أن يؤدي اختيار الأداة إلى ظهور نتيجة رقمية تقول «23» إذا كان موجّهك كما ذكرنا سابقًا.

## استكشاف الأخطاء وإصلاحها

إذا تعذّر على Copilot بدء تشغيل الخادم، فتحقق من إنشاء الخادم ومن أن
المسار المطلق المُعدّ يشير إلى `build/index.js`.

## تحقق من فهمك

إلى ماذا تشير `${workspaceFolder}` في المثال الذي يديره المحرر؟ إنها
المجلد الذي فتحته في VS Code، لذا يجب أن يكون مسار الخادم نسبيًا إلى ذلك
المجلد. يستخدم إعداد Copilot الأصلي تنسيقًا مختلفًا.

## الملخص

يستخدم إعداد Copilot الحالي والإعداد القديم الذي يديره المحرر
تنسيقين مختلفين لتسجيل خادم.

## ما التالي

تابع إلى [نقل stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->